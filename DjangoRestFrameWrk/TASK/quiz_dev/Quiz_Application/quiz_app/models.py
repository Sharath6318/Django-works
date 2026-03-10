
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.utils import timezone
from django.db import transaction


class User(AbstractUser):

    phone = models.CharField(max_length=15, unique=True)


class CommonInfo(models.Model):

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:

        abstract = True


class ProgrammingLanguage(CommonInfo):

    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Quiz(CommonInfo):

    LEVEL_CHOICES = (
    ("Expert", "Expert"),
    ("Intermediate", "Intermediate"),
    ("Beginner", "Beginner")
    )

    title = models.CharField(max_length=255, unique=True)

    description = models.TextField(null=True, blank=True)

    programming_language = models.ForeignKey(ProgrammingLanguage, on_delete=models.SET_NULL, null=True)

    level = models.CharField(max_length=50, choices=LEVEL_CHOICES, default='Beginner')

    duration_minutes = models.PositiveIntegerField(default=30, help_text="Time limit in minutes")

    is_published = models.BooleanField(default=False)

    is_active = models.BooleanField(default=True)

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='quiz')


    def __str__(self):
        return self.title



class Question(CommonInfo):

    QUESTION_TYPES = (
        ('single', 'Single Choice'),
        ('multiple', 'Multiple Choice'),
    )

    text = models.CharField(max_length=1000)

    points = models.PositiveIntegerField(default=1)

    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='questions')

    question_type = models.CharField(max_length=10, choices=QUESTION_TYPES, default='single')



    def __str__(self):
        return f"{self.quiz.title} - {self.text[:50]}"



class Choice(CommonInfo):

    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='choices')

    option = models.CharField(max_length=255)

    is_correct = models.BooleanField(default=False)


    def __str__(self):
        return self.option



class QuizAttempt(CommonInfo):

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='quiz_attempt')

    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='attempts')

    score = models.FloatField(default=0.0)

    start_time = models.DateTimeField(auto_now_add=True)

    end_time = models.DateTimeField(null=True, blank=True)

    is_completed = models.BooleanField(default=False)


    @property
    def is_expired(self):
        """Checks if the user has run out of time based on Quiz.duration_minutes"""
        if not self.start_time:
            return False
        expiry_time = self.start_time + timezone.timedelta(minutes=self.quiz.duration_minutes)
        return timezone.now() > expiry_time


    
    def __str__(self):
        return f"{self.user.username} - {self.quiz.title} - Attempt {self.id}"





class QuizResult(CommonInfo):

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='quiz_attempts', default=0)

    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='attempt', default=0)

    score = models.FloatField(default=0.0)

    total_questions = models.PositiveIntegerField(default=0)

    total_answered = models.PositiveIntegerField(default=0)

    correct_answers = models.PositiveIntegerField(default=0)

    start_time = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    end_time = models.DateTimeField(null=True, blank=True)

    is_completed = models.BooleanField(default=False)


    @property
    def percentage(self):

        if self.total_questions == 0:

            return 0
        
        return round((self.correct_answers / self.total_questions) * 100, 2)


    @property
    def is_expired(self):

        if not self.start_time:

            return False
        
        expiry_time = self.start_time + timezone.timedelta(

            minutes=self.quiz.duration_minutes

        )

        return timezone.now() > expiry_time


    def __str__(self):
        
        return f"{self.user.username} - {self.quiz.title} - Attempt {self.id}"
    

class QuizResponse(CommonInfo):

    attempt = models.ForeignKey(QuizAttempt, on_delete=models.CASCADE, related_name='responses')

    question = models.ForeignKey(Question, on_delete=models.CASCADE)

    selected_choices = models.ManyToManyField(Choice)

    class Meta:

        unique_together = ['attempt', 'question']
