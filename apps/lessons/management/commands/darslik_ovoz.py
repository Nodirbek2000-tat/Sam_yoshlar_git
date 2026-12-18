"""Darslar qadamlarini ElevenLabs bilan ovozlashtiradi.

    python manage.py darslik_ovoz                 # ovozi yo'q qadamlar, hamma darslar
    python manage.py darslik_ovoz --slug mvp      # bitta dars
    python manage.py darslik_ovoz --force         # hammasini qaytadan
"""

from django.core.management.base import BaseCommand, CommandError

from apps.lessons.models import Lesson
from apps.lessons.voice import VoiceUnavailable, voice_lesson


class Command(BaseCommand):
    help = "Dars qadamlarini ovozlashtiradi (ElevenLabs)."

    def add_arguments(self, parser):
        parser.add_argument('--slug', help="Faqat shu havoladagi darsni ovozlashtirish.")
        parser.add_argument('--force', action='store_true',
                            help="Ovozi bor qadamlarni ham qaytadan ovozlashtirish.")

    def handle(self, *args, **options):
        lessons = Lesson.objects.select_related('module').order_by('module__order', 'order', 'pk')
        if options['slug']:
            lessons = lessons.filter(slug=options['slug'])
            if not lessons.exists():
                raise CommandError(f"«{options['slug']}» havolali dars topilmadi.")

        total = 0
        for lesson in lessons:
            try:
                done = voice_lesson(lesson, force=options['force'])
            except VoiceUnavailable as error:
                raise CommandError(
                    f"«{lesson.title}» darsini ovozlashtirib bo'lmadi: {error} "
                    "ELEVENLABS_API_KEY va ELEVENLABS_VOICE_ID sozlamalarini tekshiring."
                ) from error
            total += done
            self.stdout.write(f"  {lesson.title}: {done} ta qadam ovozlashtirildi")
        self.stdout.write(self.style.SUCCESS(f"Tayyor: jami {total} ta qadam ovozlashtirildi."))
