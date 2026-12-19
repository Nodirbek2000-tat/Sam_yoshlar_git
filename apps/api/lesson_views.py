"""Startap darsliklari API: ochiq darslar, test, AI savol va panel (AI agent, ovoz, kuzatuv)."""

import json
import os
from datetime import timedelta

import anthropic
from django.conf import settings
from django.db import transaction
from django.db.models import Avg, Count, F, FloatField, Q
from django.db.models.functions import Cast
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.lessons import ai, voice
from apps.lessons.models import (Lesson, LessonModule, LessonQuestion, LessonStep, QuizAttempt,
                                 QuizQuestion)

from . import serializers as s
from .admin_views import IsPanelAdmin

#: Ovozi yo'q qadam uchun taxminiy o'qish tezligi (so'z/soniya)
WORDS_PER_SECOND = 2.4
MAX_STEPS = 20
MAX_QUESTIONS = 10
#: Panelda yuklanadigan dars videosi (nginx ham shu chegarada)
VIDEO_MAX_BYTES = 500 * 1024 * 1024
VIDEO_EXTENSIONS = {'.mp4', '.webm', '.mov', '.m4v'}


def step_seconds(step):
    if step.audio_seconds:
        return step.audio_seconds
    return max(3.0, len(step.narration.split()) / WORDS_PER_SECOND)


def step_data(request, step):
    return {
        'id': step.pk,
        'order': step.order,
        'narration': step.narration,
        'board': step.board or {},
        'audio': s.absolute(request, step.audio) if step.audio else None,
        'seconds': round(step_seconds(step), 1),
    }


def lesson_card(lesson, request=None):
    steps = list(lesson.steps.all())
    step_minutes = max(1, round(sum(step_seconds(step) for step in steps) / 60)) if steps else 0
    return {
        'id': lesson.pk,
        'slug': lesson.slug,
        'title': lesson.title,
        'summary': lesson.summary,
        'icon': lesson.icon,
        'steps_count': len(steps),
        'minutes': (lesson.video_minutes or step_minutes or 1) if lesson.video else max(1, step_minutes),
        'has_audio': bool(steps) and all(step.audio for step in steps),
        'has_video': bool(lesson.video),
        'video': s.absolute(request, lesson.video) if (request and lesson.video) else None,
        'video_minutes': lesson.video_minutes,
    }


def published_lessons():
    return (Lesson.objects.filter(is_published=True, module__is_published=True)
            .select_related('module').prefetch_related('steps', 'questions'))


# --------------------------------------------------------------------------
# Ochiq qism
# --------------------------------------------------------------------------

@api_view(['GET'])
@permission_classes([AllowAny])
def lesson_list(request):
    lessons = list(published_lessons())
    modules = []
    for module in LessonModule.objects.filter(is_published=True):
        items = [lesson_card(lesson, request) for lesson in lessons if lesson.module_id == module.pk]
        if items:
            modules.append({'id': module.pk, 'slug': module.slug, 'title': module.title,
                            'description': module.description, 'icon': module.icon,
                            'lessons': items})
    return Response({'modules': modules, 'total': len(lessons)})


@api_view(['GET'])
@permission_classes([AllowAny])
def lesson_detail(request, slug):
    ordered = list(published_lessons())
    lesson = next((item for item in ordered if item.slug == slug), None)
    if lesson is None:
        return Response({'detail': "Dars topilmadi."}, status=status.HTTP_404_NOT_FOUND)
    index = ordered.index(lesson)

    def neighbour(item):
        return {'slug': item.slug, 'title': item.title} if item else None

    return Response({
        **lesson_card(lesson, request),
        'module': {'slug': lesson.module.slug, 'title': lesson.module.title},
        'steps': [step_data(request, step) for step in lesson.steps.all()],
        # To'g'ri javob brauzerga yuborilmaydi — test serverda tekshiriladi
        'quiz': [{'id': q.pk, 'text': q.text, 'options': q.options} for q in lesson.questions.all()],
        'prev': neighbour(ordered[index - 1] if index > 0 else None),
        'next': neighbour(ordered[index + 1] if index + 1 < len(ordered) else None),
        'ai_enabled': bool(settings.ANTHROPIC_API_KEY),
    })


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def lesson_quiz(request, slug):
    lesson = get_object_or_404(published_lessons(), slug=slug)
    questions = list(lesson.questions.all())
    answers = request.data.get('answers')
    if (not isinstance(answers, list) or len(answers) != len(questions)
            or not all(isinstance(a, int) for a in answers)):
        return Response({'detail': "Hamma savolga javob bering."}, status=status.HTTP_400_BAD_REQUEST)

    results = [{'id': q.pk, 'chosen': a, 'correct': q.correct, 'is_correct': a == q.correct,
                'explanation': q.explanation} for q, a in zip(questions, answers)]
    score = sum(row['is_correct'] for row in results)
    QuizAttempt.objects.create(lesson=lesson, user=request.user, answers=answers,
                               score=score, total=len(questions))
    return Response({'score': score, 'total': len(questions), 'results': results})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def lesson_ask(request, slug):
    lesson = get_object_or_404(published_lessons(), slug=slug)
    question = str(request.data.get('question') or '').strip()
    if len(question) < 3:
        return Response({'detail': "Savolingizni yozing."}, status=status.HTTP_400_BAD_REQUEST)
    if len(question) > 1000:
        return Response({'detail': "Savol 1000 belgidan oshmasin."}, status=status.HTTP_400_BAD_REQUEST)

    since = timezone.now() - timedelta(days=1)
    used = LessonQuestion.objects.filter(user=request.user, created_at__gte=since).count()
    limit = settings.LESSON_AI_DAILY_LIMIT
    if used >= limit:
        return Response({'detail': f"Bugungi {limit} ta savol tugadi — ertaga yana so'rang."},
                        status=status.HTTP_429_TOO_MANY_REQUESTS)

    try:
        answer, tokens_in, tokens_out = ai.answer_question(lesson, question)
    except ai.AiUnavailable:
        return Response({'detail': "AI yordamchi hali ulanmagan."},
                        status=status.HTTP_503_SERVICE_UNAVAILABLE)
    except ai.AiRefused as error:
        return Response({'detail': str(error)}, status=status.HTTP_422_UNPROCESSABLE_ENTITY)
    except anthropic.APIError:
        LessonQuestion.objects.create(lesson=lesson, user=request.user, question=question,
                                      status=LessonQuestion.Status.FAILED)
        return Response({'detail': "AI hozir javob bera olmadi — birozdan keyin urinib ko'ring."},
                        status=status.HTTP_502_BAD_GATEWAY)

    LessonQuestion.objects.create(lesson=lesson, user=request.user, question=question, answer=answer,
                                  input_tokens=tokens_in, output_tokens=tokens_out)
    return Response({'answer': answer, 'remaining': max(0, limit - used - 1)})


# --------------------------------------------------------------------------
# Panel
# --------------------------------------------------------------------------

class ContentError(ValueError):
    """Qadam yoki test noto'g'ri tuzilgan — xabari adminga ko'rsatiladi."""


def clean_steps(raw):
    if not isinstance(raw, list):
        raise ContentError("Qadamlar ro'yxat bo'lsin.")
    if len(raw) > MAX_STEPS:
        raise ContentError(f"Qadamlar {MAX_STEPS} tadan oshmasin.")
    steps = []
    for number, item in enumerate(raw, 1):
        item = item if isinstance(item, dict) else {}
        narration = str(item.get('narration') or '').strip()
        if not narration:
            raise ContentError(f"{number}-qadam: ovozli matnni yozing.")
        board = item.get('board') if isinstance(item.get('board'), dict) else item
        items = []
        for entry in (board.get('items') or [])[:4]:
            if isinstance(entry, dict) and str(entry.get('label') or '').strip():
                icon = entry.get('icon') if entry.get('icon') in ai.BOARD_ICONS else 'sparkles'
                items.append({'icon': icon, 'label': str(entry['label']).strip()[:60]})
        steps.append({'narration': narration, 'board': {
            'heading': str(board.get('heading') or '').strip()[:80],
            'note': str(board.get('note') or '').strip()[:120],
            'items': items,
        }})
    return steps


def clean_quiz(raw):
    raw = raw or []
    if not isinstance(raw, list) or len(raw) > MAX_QUESTIONS:
        raise ContentError(f"Test savollari {MAX_QUESTIONS} tadan oshmasin.")
    quiz = []
    for number, item in enumerate(raw, 1):
        item = item if isinstance(item, dict) else {}
        options = [str(o).strip() for o in (item.get('options') or []) if str(o).strip()]
        text = str(item.get('text') or '').strip()
        correct = item.get('correct')
        if not text or not 2 <= len(options) <= 6:
            raise ContentError(f"{number}-savol: savol va 2-6 ta variant kerak.")
        if not isinstance(correct, int) or not 0 <= correct < len(options):
            raise ContentError(f"{number}-savol: to'g'ri javobni tanlang.")
        quiz.append({'text': text[:400], 'options': options, 'correct': correct,
                     'explanation': str(item.get('explanation') or '').strip()})
    return quiz


def save_steps(lesson, steps):
    """Qadamlarni almashtiradi; matni o'zgarmagan qadamning ovozi saqlanib qoladi."""
    old = list(lesson.steps.all())
    for order, data in enumerate(steps):
        step = old[order] if order < len(old) else LessonStep(lesson=lesson)
        if step.pk and step.narration != data['narration'] and step.audio:
            step.audio.storage.delete(step.audio.name)
            step.audio, step.audio_seconds = '', None
        step.order, step.narration, step.board = order, data['narration'], data['board']
        step.save()
    for step in old[len(steps):]:
        if step.audio:
            step.audio.storage.delete(step.audio.name)
        step.delete()


def save_quiz(lesson, quiz):
    lesson.questions.all().delete()
    QuizQuestion.objects.bulk_create(
        QuizQuestion(lesson=lesson, order=order, **data) for order, data in enumerate(quiz))


def panel_lesson(request, lesson):
    return {
        **lesson_card(lesson, request),
        'module': lesson.module_id,
        'order': lesson.order,
        'is_published': lesson.is_published,
        'steps': [step_data(request, step) for step in lesson.steps.all()],
        'quiz': [{'text': q.text, 'options': q.options, 'correct': q.correct,
                  'explanation': q.explanation} for q in lesson.questions.all()],
        'attempts': lesson.attempts.count(),
        'ai_questions': lesson.ai_questions.count(),
    }


def _json_field(value):
    """Multipart formada qadamlar/test JSON matn bo'lib keladi."""
    if isinstance(value, str):
        try:
            return json.loads(value or '[]')
        except ValueError as error:
            raise ContentError("Qadamlar yoki test noto'g'ri formatda.") from error
    return value


def _flag(value):
    return str(value).strip().lower() in ('1', 'true', 'on', 'yes')


def clean_video(upload):
    if os.path.splitext(upload.name)[1].lower() not in VIDEO_EXTENSIONS:
        raise ContentError("Video mp4, webm yoki mov formatida bo'lsin.")
    if upload.size > VIDEO_MAX_BYTES:
        raise ContentError("Video 500 MB dan oshmasin — 720p ga siqib yuklang.")
    return upload


def apply_lesson(request, lesson):
    """Panel formasi (JSON yoki multipart): maydonlar, video, qadamlar va test."""
    data = request.data
    if 'module' in data:
        lesson.module = get_object_or_404(LessonModule, pk=data.get('module'))
    for field, limit in (('title', 200), ('summary', 400), ('icon', 40)):
        if field in data:
            setattr(lesson, field, str(data.get(field) or '').strip()[:limit])
    if 'order' in data:
        lesson.order = int(data.get('order') or 0)
    if 'is_published' in data:
        lesson.is_published = _flag(data.get('is_published'))
    if 'video_minutes' in data:
        minutes = str(data.get('video_minutes') or '').strip()
        lesson.video_minutes = int(minutes) if minutes.isdigit() else None
    upload = request.FILES.get('video')
    video = clean_video(upload) if upload else None
    old_video = lesson.video.name if lesson.video and (video or _flag(data.get('remove_video'))) else ''
    if not lesson.title:
        raise ContentError("Dars nomini yozing.")
    steps = clean_steps(_json_field(data['steps'])) if 'steps' in data else None
    quiz = clean_quiz(_json_field(data['quiz'])) if 'quiz' in data else None
    with transaction.atomic():
        if video:
            lesson.video = video
        elif old_video:
            lesson.video = ''
        lesson.save()
        if old_video:
            lesson.video.storage.delete(old_video)
        if steps is not None:
            save_steps(lesson, steps)
        if quiz is not None:
            save_quiz(lesson, quiz)
    return lesson


def panel_lessons():
    return Lesson.objects.select_related('module').prefetch_related('steps', 'questions')


class PanelLessons(APIView):
    permission_classes = [IsPanelAdmin]

    def get(self, request):
        return Response({
            'modules': [{'id': m.pk, 'title': m.title, 'icon': m.icon}
                        for m in LessonModule.objects.all()],
            'lessons': [panel_lesson(request, lesson) for lesson in panel_lessons()],
            'ai_enabled': bool(settings.ANTHROPIC_API_KEY),
            'voice_enabled': bool(settings.ELEVENLABS_API_KEY and settings.ELEVENLABS_VOICE_ID),
        })

    def post(self, request):
        if 'module' not in request.data:
            return Response({'module': ["Bo'limni tanlang."]}, status=status.HTTP_400_BAD_REQUEST)
        try:
            lesson = apply_lesson(request, Lesson())
        except ContentError as error:
            return Response({'detail': str(error)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(panel_lesson(request, panel_lessons().get(pk=lesson.pk)),
                        status=status.HTTP_201_CREATED)


class PanelLessonDetail(APIView):
    permission_classes = [IsPanelAdmin]

    def get(self, request, pk):
        return Response(panel_lesson(request, get_object_or_404(panel_lessons(), pk=pk)))

    def patch(self, request, pk):
        lesson = get_object_or_404(Lesson, pk=pk)
        try:
            apply_lesson(request, lesson)
        except ContentError as error:
            return Response({'detail': str(error)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(panel_lesson(request, panel_lessons().get(pk=pk)))

    def delete(self, request, pk):
        lesson = get_object_or_404(Lesson, pk=pk)
        if lesson.video:
            lesson.video.storage.delete(lesson.video.name)
        for step in lesson.steps.exclude(audio=''):
            step.audio.storage.delete(step.audio.name)
        lesson.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(['POST'])
@permission_classes([IsPanelAdmin])
def panel_lesson_agent(request):
    """AI agent: admin matnidan dars qoralamasi (saytda ko'rinmaydi, admin tekshiradi)."""
    module = get_object_or_404(LessonModule, pk=request.data.get('module'))
    title = str(request.data.get('title') or '').strip()[:200]
    text = str(request.data.get('text') or '').strip()
    if not title or len(text) < 100:
        return Response({'detail': "Dars nomi va kamida 100 belgili matn kerak."},
                        status=status.HTTP_400_BAD_REQUEST)
    try:
        draft = ai.draft_lesson(title, text)
        steps, quiz = clean_steps(draft.get('steps')), clean_quiz(draft.get('quiz'))
    except ai.AiUnavailable:
        return Response({'detail': "AI hali ulanmagan: serverga ANTHROPIC_API_KEY qo'shing."},
                        status=status.HTTP_503_SERVICE_UNAVAILABLE)
    except ai.AiRefused as error:
        return Response({'detail': str(error)}, status=status.HTTP_422_UNPROCESSABLE_ENTITY)
    except (anthropic.APIError, ValueError) as error:
        return Response({'detail': f"AI dars tuza olmadi: {error}"}, status=status.HTTP_502_BAD_GATEWAY)

    with transaction.atomic():
        lesson = Lesson.objects.create(module=module, title=title, is_published=False,
                                       summary=str(draft.get('summary') or '')[:400],
                                       order=module.lessons.count())
        save_steps(lesson, steps)
        save_quiz(lesson, quiz)
    return Response(panel_lesson(request, panel_lessons().get(pk=lesson.pk)),
                    status=status.HTTP_201_CREATED)


@api_view(['POST'])
@permission_classes([IsPanelAdmin])
def panel_lesson_voice(request, pk):
    lesson = get_object_or_404(Lesson, pk=pk)
    try:
        done = voice.voice_lesson(lesson, force=bool(request.data.get('force')))
    except voice.VoiceUnavailable as error:
        return Response({'detail': str(error)}, status=status.HTTP_503_SERVICE_UNAVAILABLE)
    return Response({'voiced': done, **panel_lesson(request, panel_lessons().get(pk=pk))})


@api_view(['GET'])
@permission_classes([IsPanelAdmin])
def panel_lesson_questions(request):
    """Kuzatuv: AI'ga berilgan savollar va har dars bo'yicha test natijalari."""
    questions = LessonQuestion.objects.select_related('user', 'lesson')[:200]
    stats = (Lesson.objects.annotate(
        attempts_count=Count('attempts'),
        avg_percent=Avg(Cast(F('attempts__score'), FloatField()) * 100.0
                        / Cast(F('attempts__total'), FloatField()),
                        filter=Q(attempts__total__gt=0)),
        people=Count('attempts__user', distinct=True),
    ).filter(attempts_count__gt=0).order_by('-attempts_count'))
    return Response({
        'questions': [{
            'id': q.pk, 'lesson': q.lesson.title, 'lesson_slug': q.lesson.slug,
            'user': q.user.full_name or q.user.email, 'question': q.question,
            'answer': q.answer, 'status': q.status, 'created_at': q.created_at,
        } for q in questions],
        'quiz_stats': [{
            'lesson': lesson.title, 'attempts': lesson.attempts_count, 'people': lesson.people,
            'avg_percent': round(lesson.avg_percent or 0),
        } for lesson in stats],
    })
