"""Tayyor startap darsliklarini (3 bo'lim, 10 dars) bazaga yozadi.

Qayta ishga tushirsa takrorlanmaydi: bo'lim va darslar nomi bo'yicha topilib yangilanadi,
qadamlar va test almashtiriladi (matni o'zgarmagan qadamning ovozi saqlanadi).

    python manage.py seed_darsliklar           # darslar saytda ko'rinadi
    python manage.py seed_darsliklar --draft   # darslar qoralama bo'lib qoladi
"""

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from apps.api.lesson_views import ContentError, clean_quiz, clean_steps, save_quiz, save_steps
from apps.lessons.models import Lesson, LessonModule
from apps.lessons.seed_content import curriculum


class Command(BaseCommand):
    help = "Tayyor startap darsliklarini (bo'limlar, darslar, qadamlar, testlar) yaratadi yoki yangilaydi."

    def add_arguments(self, parser):
        parser.add_argument('--draft', action='store_true',
                            help="Darslarni qoralama (saytda ko'rinmaydigan) qilib saqlash.")

    def handle(self, *args, **options):
        published = not options['draft']
        total = 0
        with transaction.atomic():
            for module_order, data in enumerate(curriculum(), 1):
                module = self.save_module(data, module_order)
                for lesson_order, lesson_data in enumerate(data['lessons'], 1):
                    lesson, created = self.save_lesson(module, lesson_data, lesson_order, published)
                    total += 1
                    action = "yaratildi" if created else "yangilandi"
                    self.stdout.write(f"  {module.title} → {lesson.title}: {action} "
                                      f"({lesson.steps.count()} qadam, {lesson.questions.count()} savol)")
        state = "saytda" if published else "qoralama"
        self.stdout.write(self.style.SUCCESS(f"Tayyor: {total} ta dars ({state})."))

    @staticmethod
    def save_module(data, order):
        module, created = LessonModule.objects.get_or_create(
            title=data['title'],
            defaults={'description': data['description'], 'icon': data['icon'], 'order': order},
        )
        if not created:
            module.description, module.icon, module.order = data['description'], data['icon'], order
            module.save(update_fields=['description', 'icon', 'order', 'updated_at'])
        return module

    @staticmethod
    def save_lesson(module, data, order, published):
        try:
            steps, quiz = clean_steps(data['steps']), clean_quiz(data['quiz'])
        except ContentError as error:
            raise CommandError(f"«{data['title']}» darsida xato: {error}") from error
        lesson, created = Lesson.objects.update_or_create(
            title=data['title'],
            defaults={'module': module, 'summary': data['summary'], 'icon': data['icon'],
                      'order': order, 'is_published': published},
        )
        save_steps(lesson, steps)
        save_quiz(lesson, quiz)
        return lesson, created
