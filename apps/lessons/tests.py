"""Tayyor darsliklar (seed_darsliklar) va ovozlashtirish (darslik_ovoz) buyruqlari testlari."""

from io import StringIO
from unittest import mock

from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase

from apps.lessons import ai, voice
from apps.lessons.models import Lesson, LessonModule, LessonStep, QuizQuestion


def seed(*args):
    call_command('seed_darsliklar', *args, stdout=StringIO())


class SeedLessonsTests(TestCase):
    def test_creates_ten_full_lessons(self):
        seed()
        self.assertEqual(LessonModule.objects.count(), 3)
        lessons = Lesson.objects.prefetch_related('steps', 'questions')
        self.assertEqual(lessons.count(), 10)
        for lesson in lessons:
            steps, questions = list(lesson.steps.all()), list(lesson.questions.all())
            self.assertTrue(lesson.is_published)
            self.assertTrue(lesson.summary, lesson.title)
            self.assertTrue(6 <= len(steps) <= 10, f"{lesson.title}: {len(steps)} qadam")
            self.assertEqual(len(questions), 4, lesson.title)
            for step in steps:
                self.assertTrue(step.narration and step.board['heading'], lesson.title)
                self.assertLessEqual(len(step.board['items']), 4, lesson.title)
                for item in step.board['items']:
                    self.assertIn(item['icon'], ai.BOARD_ICONS, f"{lesson.title}: {item}")
            for q in questions:
                self.assertEqual(len(q.options), 4, q.text)
                self.assertTrue(0 <= q.correct < len(q.options), q.text)
                self.assertTrue(q.explanation, q.text)

    def test_correct_answers_vary(self):
        seed()
        self.assertEqual(set(QuizQuestion.objects.values_list('correct', flat=True)), {0, 1, 2, 3})

    def test_lesson_and_module_icons_are_known(self):
        seed()
        for icon in [*Lesson.objects.values_list('icon', flat=True),
                     *LessonModule.objects.values_list('icon', flat=True)]:
            self.assertIn(icon, ai.BOARD_ICONS)

    def test_running_twice_does_not_duplicate(self):
        seed()
        counts = (LessonModule.objects.count(), Lesson.objects.count(),
                  LessonStep.objects.count(), QuizQuestion.objects.count())
        seed()
        self.assertEqual((LessonModule.objects.count(), Lesson.objects.count(),
                          LessonStep.objects.count(), QuizQuestion.objects.count()), counts)

    def test_draft_flag_hides_lessons(self):
        seed('--draft')
        self.assertFalse(Lesson.objects.filter(is_published=True).exists())
        self.assertEqual(self.client.get('/api/v1/darsliklar/').json()['total'], 0)


class VoiceCommandTests(TestCase):
    def setUp(self):
        seed()
        self.lesson = Lesson.objects.get(title="MVP: eng kichik mahsulot")
        self.addCleanup(self.delete_audio)

    @staticmethod
    def delete_audio():
        for step in LessonStep.objects.exclude(audio=''):
            step.audio.storage.delete(step.audio.name)

    def test_voices_one_lesson(self):
        out = StringIO()
        with mock.patch.object(voice, 'synthesize', return_value=b'\x00' * 16000) as synth:
            call_command('darslik_ovoz', slug=self.lesson.slug, stdout=out)
        steps = list(self.lesson.steps.all())
        self.assertEqual(synth.call_count, len(steps))
        self.assertTrue(all(step.audio and step.audio_seconds == 1.0 for step in steps))
        self.assertIn(f"{len(steps)} ta qadam", out.getvalue())
        self.assertFalse(LessonStep.objects.exclude(lesson=self.lesson).exclude(audio='').exists())

        # Ovozi borlar qaytadan yuborilmaydi, --force bilan esa yuboriladi
        with mock.patch.object(voice, 'synthesize', return_value=b'\x00' * 16000) as synth:
            call_command('darslik_ovoz', slug=self.lesson.slug, stdout=StringIO())
            self.assertEqual(synth.call_count, 0)
            call_command('darslik_ovoz', slug=self.lesson.slug, force=True, stdout=StringIO())
            self.assertEqual(synth.call_count, len(steps))

    def test_reseed_keeps_audio_of_unchanged_steps(self):
        with mock.patch.object(voice, 'synthesize', return_value=b'\x00' * 16000):
            call_command('darslik_ovoz', slug=self.lesson.slug, stdout=StringIO())
        seed()
        self.assertFalse(self.lesson.steps.filter(audio='').exists())

    def test_voice_unavailable_raises_command_error(self):
        with mock.patch.object(voice, 'synthesize', side_effect=voice.VoiceUnavailable("ElevenLabs sozlanmagan.")):
            with self.assertRaisesMessage(CommandError, "ElevenLabs sozlanmagan."):
                call_command('darslik_ovoz', stdout=StringIO())

    def test_unknown_slug(self):
        with self.assertRaises(CommandError):
            call_command('darslik_ovoz', slug='yoq-dars', stdout=StringIO())
