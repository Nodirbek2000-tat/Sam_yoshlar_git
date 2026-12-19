"""Startap darsliklari API testlari. Claude va ElevenLabs chaqiruvlari soxtalashtirilgan."""

from unittest import mock

from django.contrib.auth import get_user_model
from django.test import TestCase, override_settings

from apps.lessons import ai, voice
from apps.lessons.models import Lesson, LessonModule, LessonQuestion, LessonStep, QuizAttempt, QuizQuestion

from .auth_views import tokens_for

User = get_user_model()
BASE = '/api/v1/darsliklar/'
PANEL = '/api/v1/panel/darsliklar/'


def auth(user):
    return {'HTTP_AUTHORIZATION': f"Bearer {tokens_for(user)['access']}"}


def make_lesson(module, title="Muammo va g'oya", published=True, order=0):
    lesson = Lesson.objects.create(module=module, title=title, is_published=published, order=order)
    LessonStep.objects.create(lesson=lesson, order=0, narration="Startap muammodan boshlanadi.",
                              board={'heading': "Muammo", 'note': "", 'items': []})
    QuizQuestion.objects.create(lesson=lesson, order=0, text="Startap nimadan boshlanadi?",
                                options=["G'oyadan", "Muammodan"], correct=1, explanation="Muammo birinchi.")
    QuizQuestion.objects.create(lesson=lesson, order=1, text="MVP nima?",
                                options=["Kichik mahsulot", "Katta zavod"], correct=0)
    return lesson


class LessonPublicTests(TestCase):
    def setUp(self):
        self.module = LessonModule.objects.create(title="G'oya va mijoz")
        self.lesson = make_lesson(self.module)
        self.draft = make_lesson(self.module, title="Qoralama", published=False, order=1)
        self.user = User.objects.create_user(email='u@test.uz', full_name="Yosh", telegram_id=1001)

    def test_list_hides_drafts(self):
        data = self.client.get(BASE).json()
        titles = [l['title'] for m in data['modules'] for l in m['lessons']]
        self.assertEqual(titles, [self.lesson.title])

    def test_detail_does_not_leak_correct_answers(self):
        data = self.client.get(f"{BASE}{self.lesson.slug}/").json()
        self.assertEqual(len(data['steps']), 1)
        self.assertNotIn('correct', data['quiz'][0])
        self.assertEqual(self.client.get(f"{BASE}{self.draft.slug}/").status_code, 404)

    def test_quiz_scored_on_server_and_saved(self):
        url = f"{BASE}{self.lesson.slug}/test/"
        self.assertEqual(self.client.post(url, {'answers': [1, 0]}, content_type='application/json').status_code, 401)
        response = self.client.post(url, {'answers': [1, 1]}, content_type='application/json', **auth(self.user))
        self.assertEqual(response.status_code, 200)
        self.assertEqual((response.json()['score'], response.json()['total']), (1, 2))
        self.assertEqual(QuizAttempt.objects.get().score, 1)

    def test_quiz_requires_every_answer(self):
        response = self.client.post(f"{BASE}{self.lesson.slug}/test/", {'answers': [1]},
                                    content_type='application/json', **auth(self.user))
        self.assertEqual(response.status_code, 400)

    @override_settings(ANTHROPIC_API_KEY='')
    def test_ask_without_key_says_not_connected(self):
        response = self.client.post(f"{BASE}{self.lesson.slug}/savol/", {'question': "MVP nima?"},
                                    content_type='application/json', **auth(self.user))
        self.assertEqual(response.status_code, 503)

    @override_settings(ANTHROPIC_API_KEY='test', LESSON_AI_DAILY_LIMIT=1)
    def test_ask_logs_question_and_enforces_daily_limit(self):
        url = f"{BASE}{self.lesson.slug}/savol/"
        with mock.patch.object(ai, 'answer_question', return_value=("Muammo — og'riq.", 10, 5)):
            first = self.client.post(url, {'question': "Muammo nima?"}, content_type='application/json',
                                     **auth(self.user))
            second = self.client.post(url, {'question': "Yana savol"}, content_type='application/json',
                                      **auth(self.user))
        self.assertEqual(first.status_code, 200)
        self.assertEqual(first.json()['answer'], "Muammo — og'riq.")
        self.assertEqual(second.status_code, 429)
        saved = LessonQuestion.objects.get()
        self.assertEqual((saved.question, saved.output_tokens), ("Muammo nima?", 5))


class LessonPanelTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(email='a@test.uz', password='x', full_name="Admin",
                                                   telegram_id=500)
        self.user = User.objects.create_user(email='u@test.uz', full_name="Yosh", telegram_id=1001)
        self.module = LessonModule.objects.create(title="Sotuv")

    def payload(self, **extra):
        return {'module': self.module.pk, 'title': "Birinchi 10 mijoz", 'is_published': True,
                'steps': [{'narration': "Birinchi mijozni tanishlardan qidiring.",
                           'board': {'heading': "10 mijoz", 'items': [{'icon': 'users', 'label': "Tanishlar"},
                                                                     {'icon': 'yo-q', 'label': "Noma'lum"}]}}],
                'quiz': [{'text': "Qayerdan boshlaysiz?", 'options': ["Reklama", "Tanishlar"], 'correct': 1}],
                **extra}

    def test_only_admin(self):
        self.assertEqual(self.client.get(PANEL, **auth(self.user)).status_code, 404)  # panel yashirin

    def test_create_and_update_lesson(self):
        response = self.client.post(PANEL, self.payload(), content_type='application/json', **auth(self.admin))
        self.assertEqual(response.status_code, 201, response.content)
        data = response.json()
        self.assertEqual(data['steps'][0]['board']['items'][1]['icon'], 'sparkles')  # noma'lum ikonka
        self.assertEqual(data['quiz'][0]['correct'], 1)
        bad = self.client.patch(f"{PANEL}{data['id']}/", {'quiz': [{'text': "X", 'options': ["a", "b"],
                                                                    'correct': 5}]},
                                content_type='application/json', **auth(self.admin))
        self.assertEqual(bad.status_code, 400)
        ok = self.client.patch(f"{PANEL}{data['id']}/", {'title': "Yangi nom"},
                               content_type='application/json', **auth(self.admin))
        self.assertEqual(ok.json()['title'], "Yangi nom")
        self.assertEqual(len(ok.json()['steps']), 1)

    def test_agent_creates_unpublished_draft(self):
        draft = {'summary': "Qisqa", 'steps': self.payload()['steps'], 'quiz': self.payload()['quiz']}
        with mock.patch.object(ai, 'draft_lesson', return_value=draft):
            response = self.client.post(f"{PANEL}agent/", {'module': self.module.pk, 'title': "Sotuv",
                                                           'text': "a" * 150},
                                        content_type='application/json', **auth(self.admin))
        self.assertEqual(response.status_code, 201, response.content)
        self.assertFalse(Lesson.objects.get().is_published)

    @override_settings(ANTHROPIC_API_KEY='')
    def test_agent_without_key(self):
        response = self.client.post(f"{PANEL}agent/", {'module': self.module.pk, 'title': "Sotuv",
                                                       'text': "a" * 150},
                                    content_type='application/json', **auth(self.admin))
        self.assertEqual(response.status_code, 503)

    @override_settings(ELEVENLABS_API_KEY='k', ELEVENLABS_VOICE_ID='v')
    def test_voice_saves_audio_and_duration(self):
        lesson = make_lesson(self.module)
        with mock.patch.object(voice, 'synthesize', return_value=b'\x00' * 16000):
            response = self.client.post(f"{PANEL}{lesson.pk}/ovoz/", {}, content_type='application/json',
                                        **auth(self.admin))
        self.assertEqual(response.status_code, 200, response.content)
        step = lesson.steps.get()
        self.assertEqual(step.audio_seconds, 1.0)
        step.audio.storage.delete(step.audio.name)

    def test_questions_dashboard(self):
        lesson = make_lesson(self.module)
        LessonQuestion.objects.create(lesson=lesson, user=self.user, question="Savol", answer="Javob")
        QuizAttempt.objects.create(lesson=lesson, user=self.user, answers=[1, 0], score=2, total=2)
        data = self.client.get(f"{PANEL}savollar/", **auth(self.admin)).json()
        self.assertEqual(data['questions'][0]['user'], "Yosh")
        self.assertEqual(data['quiz_stats'][0]['avg_percent'], 100)


class LessonVideoTests(TestCase):
    """O'zimiz montaj qilgan videoni panelda yuklash (API kalitlarisiz)."""

    def setUp(self):
        from django.core.files.uploadedfile import SimpleUploadedFile
        self.file = SimpleUploadedFile
        self.admin = User.objects.create_superuser(email='a@test.uz', password='x', full_name="Admin",
                                                   telegram_id=500)
        self.module = LessonModule.objects.create(title="Sotuv")

    def upload(self, name='dars.mp4', **extra):
        data = {'module': self.module.pk, 'title': "Videoli dars", 'is_published': 'true',
                'video_minutes': '12', 'steps': '[]',
                'quiz': '[{"text": "Savol?", "options": ["Ha", "Yo\'q"], "correct": 0}]',
                'video': self.file(name, b'\x00' * 64, content_type='video/mp4'), **extra}
        return self.client.post(PANEL, data, **auth(self.admin))

    def test_video_lesson_without_board_steps(self):
        response = self.upload()
        self.assertEqual(response.status_code, 201, response.content)
        lesson = Lesson.objects.get()
        self.assertTrue(lesson.is_published)
        self.assertEqual(lesson.steps.count(), 0)
        public = self.client.get(f"{BASE}{lesson.slug}/").json()
        self.assertTrue(public['video'].endswith('.mp4'))
        self.assertEqual(public['minutes'], 12)
        self.assertEqual(len(public['quiz']), 1)
        # Videoni olib tashlash fayl bilan birga
        name = lesson.video.name
        self.client.patch(f"{PANEL}{lesson.pk}/", {'remove_video': True}, content_type='application/json',
                          **auth(self.admin))
        lesson.refresh_from_db()
        self.assertFalse(lesson.video)
        self.assertFalse(lesson.video.storage.exists(name))

    def test_rejects_non_video_file(self):
        response = self.upload(name='virus.exe')
        self.assertEqual(response.status_code, 400)
        self.assertEqual(Lesson.objects.count(), 0)

    def test_false_string_keeps_lesson_hidden(self):
        response = self.upload(is_published='false')
        lesson = Lesson.objects.get(pk=response.json()['id'])
        self.assertFalse(lesson.is_published)
        lesson.video.storage.delete(lesson.video.name)
