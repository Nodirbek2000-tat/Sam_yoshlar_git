"""Startap darsliklari: bo'limlar → darslar → doska qadamlari, test va AI savollari.

Har bir dars «AI doska»da qadamma-qadam ko'rsatiladi: qadamning ovozi
(`narration`) pastda matn bo'lib chiqadi, doskada esa sarlavha, izoh va
ikonkali bandlar (`board`) chizilib boradi. Dars oxirida test bor, tushunmagan
joyini o'quvchi AI'dan so'raydi — admin hammasini panelda kuzatadi.
"""

from django.conf import settings
from django.db import models
from django.utils.text import slugify

from apps.core.models import TimeStampedModel


def _unique_slug(model, text, pk):
    base = slugify(text)[:200] or 'dars'
    slug, n = base, 2
    while model.objects.filter(slug=slug).exclude(pk=pk).exists():
        slug, n = f"{base}-{n}", n + 1
    return slug


class LessonModule(TimeStampedModel):
    """Bo'lim: «G'oya va mijoz», «Sotuv», «Pitch va investor»…"""

    title = models.CharField("Nomi", max_length=150)
    slug = models.SlugField("Havola", max_length=170, unique=True, blank=True)
    description = models.CharField("Qisqacha", max_length=300, blank=True)
    #: Saytdagi ikonka nomi (lucide), masalan `rocket`
    icon = models.CharField("Ikonka", max_length=40, default='book-open')
    order = models.PositiveSmallIntegerField("Tartib", default=0)
    is_published = models.BooleanField("Saytda ko'rinadi", default=True)

    class Meta:
        verbose_name = "Darslik bo'limi"
        verbose_name_plural = "Darslik bo'limlari"
        ordering = ['order', 'pk']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = _unique_slug(LessonModule, self.title, self.pk)
        super().save(*args, **kwargs)


class Lesson(TimeStampedModel):
    module = models.ForeignKey(LessonModule, verbose_name="Bo'lim", on_delete=models.CASCADE,
                               related_name='lessons')
    title = models.CharField("Nomi", max_length=200)
    slug = models.SlugField("Havola", max_length=220, unique=True, blank=True)
    summary = models.CharField("Qisqacha", max_length=400, blank=True)
    icon = models.CharField("Ikonka", max_length=40, default='lightbulb')
    order = models.PositiveSmallIntegerField("Tartib", default=0)
    #: O'zimiz yozib montaj qilgan dars videosi — bo'lsa, doska o'rniga shu ko'rsatiladi
    video = models.FileField("Video", upload_to='darslar/video/%Y/%m/', blank=True)
    video_minutes = models.PositiveSmallIntegerField("Video davomiyligi (daqiqa)", null=True, blank=True)
    # AI agent tayyorlagan dars admin tekshirmaguncha saytda chiqmaydi
    is_published = models.BooleanField("Saytda ko'rinadi", default=False)

    class Meta:
        verbose_name = "Dars"
        verbose_name_plural = "Darslar"
        ordering = ['module__order', 'order', 'pk']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = _unique_slug(Lesson, self.title, self.pk)
        super().save(*args, **kwargs)

    def transcript(self):
        """Butun dars matni — «Dars matni» oynasi va AI uchun kontekst."""
        return '\n\n'.join(step.narration for step in self.steps.all())


class LessonStep(TimeStampedModel):
    """Doskadagi bitta qadam.

    `board` = {"heading": "…", "note": "…", "items": [{"icon": "users", "label": "…"}]}
    """

    lesson = models.ForeignKey(Lesson, verbose_name="Dars", on_delete=models.CASCADE,
                               related_name='steps')
    order = models.PositiveSmallIntegerField("Tartib", default=0)
    narration = models.TextField("Ovozli matn")
    board = models.JSONField("Doska", default=dict, blank=True)
    audio = models.FileField("Ovoz", upload_to='darslar/ovoz/%Y/%m/', blank=True)
    audio_seconds = models.FloatField("Ovoz davomiyligi (s)", null=True, blank=True)

    class Meta:
        verbose_name = "Dars qadami"
        verbose_name_plural = "Dars qadamlari"
        ordering = ['order', 'pk']

    def __str__(self):
        return f"{self.lesson} — {self.order + 1}-qadam"


class QuizQuestion(TimeStampedModel):
    lesson = models.ForeignKey(Lesson, verbose_name="Dars", on_delete=models.CASCADE,
                               related_name='questions')
    order = models.PositiveSmallIntegerField("Tartib", default=0)
    text = models.CharField("Savol", max_length=400)
    options = models.JSONField("Javob variantlari", default=list)
    correct = models.PositiveSmallIntegerField("To'g'ri javob (0 dan)")
    explanation = models.TextField("Izoh", blank=True)

    class Meta:
        verbose_name = "Test savoli"
        verbose_name_plural = "Test savollari"
        ordering = ['order', 'pk']

    def __str__(self):
        return self.text


class QuizAttempt(TimeStampedModel):
    lesson = models.ForeignKey(Lesson, verbose_name="Dars", on_delete=models.CASCADE,
                               related_name='attempts')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="Foydalanuvchi",
                             on_delete=models.CASCADE, related_name='quiz_attempts')
    answers = models.JSONField("Javoblar", default=list)
    score = models.PositiveSmallIntegerField("To'g'ri javoblar")
    total = models.PositiveSmallIntegerField("Savollar soni")

    class Meta:
        verbose_name = "Test natijasi"
        verbose_name_plural = "Test natijalari"
        ordering = ['-created_at']


class LessonQuestion(TimeStampedModel):
    """O'quvchining AI'ga bergan savoli va javob — admin panelda kuzatiladi."""

    class Status(models.TextChoices):
        ANSWERED = 'answered', "Javob berildi"
        FAILED = 'failed', "Xato"

    lesson = models.ForeignKey(Lesson, verbose_name="Dars", on_delete=models.CASCADE,
                               related_name='ai_questions')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="Foydalanuvchi",
                             on_delete=models.CASCADE, related_name='lesson_questions')
    question = models.TextField("Savol")
    answer = models.TextField("Javob", blank=True)
    status = models.CharField("Holat", max_length=10, choices=Status.choices,
                              default=Status.ANSWERED)
    input_tokens = models.PositiveIntegerField(default=0)
    output_tokens = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "AI savoli"
        verbose_name_plural = "AI savollari"
        ordering = ['-created_at']
        indexes = [models.Index(fields=['user', 'created_at'])]
