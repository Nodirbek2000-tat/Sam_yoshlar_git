from django.contrib import admin

from .models import Lesson, LessonModule, LessonQuestion, LessonStep, QuizAttempt, QuizQuestion


@admin.register(LessonModule)
class LessonModuleAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_published']
    list_editable = ['order', 'is_published']


class StepInline(admin.StackedInline):
    model = LessonStep
    extra = 0


class QuizInline(admin.StackedInline):
    model = QuizQuestion
    extra = 0


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ['title', 'module', 'order', 'is_published']
    list_filter = ['module', 'is_published']
    inlines = [StepInline, QuizInline]


@admin.register(LessonQuestion)
class LessonQuestionAdmin(admin.ModelAdmin):
    list_display = ['user', 'lesson', 'status', 'created_at']
    list_filter = ['status', 'lesson']
    readonly_fields = ['input_tokens', 'output_tokens']


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ['user', 'lesson', 'score', 'total', 'created_at']
    list_filter = ['lesson']
