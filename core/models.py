from django.db import models
from django.utils import timezone


class Category(models.Model):
    TRACK_CHOICES = [
        ('python', 'Python Developer'),
        ('django', 'Django Developer'),
        ('general', 'Software Developer'),
        ('algorithms', 'Algorithms & Data Structures'),
        ('codility', 'Codility Challenges'),
    ]
    name = models.CharField(max_length=100)
    track = models.CharField(max_length=20, choices=TRACK_CHOICES, default='python')
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, default='fa-code')
    order = models.IntegerField(default=0)

    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class Question(models.Model):
    TYPE_CHOICES = [
        ('mcq', 'Multiple Choice'),
        ('written', 'Written / Conceptual'),
        ('coding', 'Coding Challenge'),
    ]
    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
    ]

    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='questions')
    question_type = models.CharField(max_length=10, choices=TYPE_CHOICES, default='mcq')
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES, default='medium')
    text = models.TextField()
    explanation = models.TextField(blank=True)
    hints = models.TextField(blank=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    # MCQ fields
    option_a = models.TextField(blank=True)
    option_b = models.TextField(blank=True)
    option_c = models.TextField(blank=True)
    option_d = models.TextField(blank=True)
    correct_option = models.CharField(max_length=1, blank=True)

    # Written / model answer
    model_answer = models.TextField(blank=True)

    # Coding challenge fields
    starter_code = models.TextField(blank=True)
    test_cases = models.TextField(blank=True)
    expected_output = models.TextField(blank=True)
    time_limit = models.IntegerField(default=5)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['category', 'difficulty', 'order']

    def __str__(self):
        return f'[{self.category}] {self.text[:60]}'

    def difficulty_badge_class(self):
        return {'easy': 'badge-easy', 'medium': 'badge-medium', 'hard': 'badge-hard'}.get(self.difficulty, '')


class PracticeSession(models.Model):
    TRACK_CHOICES = [
        ('python', 'Python Developer'),
        ('django', 'Django Developer'),
        ('general', 'Software Developer'),
        ('algorithms', 'Algorithms & Data Structures'),
        ('codility', 'Codility Challenges'),
        ('mixed', 'Mixed / All Topics'),
    ]
    session_key = models.CharField(max_length=40, blank=True)
    track = models.CharField(max_length=20, choices=TRACK_CHOICES, default='mixed')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    started_at = models.DateTimeField(default=timezone.now)
    completed_at = models.DateTimeField(null=True, blank=True)
    total_questions = models.IntegerField(default=0)
    correct = models.IntegerField(default=0)
    score_pct = models.FloatField(default=0.0)
    grade = models.CharField(max_length=2, blank=True)
    time_spent_seconds = models.IntegerField(default=0)
    is_complete = models.BooleanField(default=False)

    class Meta:
        ordering = ['-started_at']

    def __str__(self):
        return f'Session {self.id} — {self.track} — {self.score_pct:.0f}%'

    def compute_grade(self):
        p = self.score_pct
        if p >= 90: return 'A+'
        if p >= 85: return 'A'
        if p >= 80: return 'A-'
        if p >= 77: return 'B+'
        if p >= 73: return 'B'
        if p >= 70: return 'B-'
        if p >= 67: return 'C+'
        if p >= 63: return 'C'
        if p >= 60: return 'C-'
        if p >= 55: return 'D'
        return 'F'

    def save(self, *args, **kwargs):
        if self.total_questions > 0:
            self.score_pct = round((self.correct / self.total_questions) * 100, 1)
        self.grade = self.compute_grade()
        super().save(*args, **kwargs)


class UserAnswer(models.Model):
    session = models.ForeignKey(PracticeSession, on_delete=models.CASCADE, related_name='answers')
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    user_answer = models.TextField(blank=True)
    is_correct = models.BooleanField(default=False)
    self_graded = models.BooleanField(default=False)
    time_taken_seconds = models.IntegerField(default=0)
    answered_at = models.DateTimeField(default=timezone.now)
    code_output = models.TextField(blank=True)

    class Meta:
        ordering = ['answered_at']

    def __str__(self):
        return f'Answer to Q{self.question_id} — {"✓" if self.is_correct else "✗"}'


class CategoryProgress(models.Model):
    session_key = models.CharField(max_length=40)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    attempts = models.IntegerField(default=0)
    correct = models.IntegerField(default=0)
    last_attempted = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ('session_key', 'category')

    def accuracy(self):
        if self.attempts == 0:
            return 0
        return round((self.correct / self.attempts) * 100, 1)

    def strength_label(self):
        a = self.accuracy()
        if a >= 80: return 'strength'
        if a >= 60: return 'moderate'
        return 'weakness'
