from django.contrib import admin
from .models import Category, Question, PracticeSession, UserAnswer, CategoryProgress


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'track', 'order']
    list_filter = ['track']


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['text', 'category', 'question_type', 'difficulty', 'is_active']
    list_filter = ['question_type', 'difficulty', 'category', 'is_active']
    search_fields = ['text']


@admin.register(PracticeSession)
class PracticeSessionAdmin(admin.ModelAdmin):
    list_display = ['id', 'track', 'score_pct', 'grade', 'total_questions', 'correct', 'is_complete', 'started_at']
    list_filter = ['track', 'is_complete']


@admin.register(UserAnswer)
class UserAnswerAdmin(admin.ModelAdmin):
    list_display = ['session', 'question', 'is_correct', 'answered_at']
    list_filter = ['is_correct']


@admin.register(CategoryProgress)
class CategoryProgressAdmin(admin.ModelAdmin):
    list_display = ['session_key', 'category', 'attempts', 'correct', 'last_attempted']
