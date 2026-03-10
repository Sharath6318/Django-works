"""
URL configuration for Quiz_Application project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from rest_framework.authtoken.views import ObtainAuthToken

from quiz_app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('token/', ObtainAuthToken.as_view()),
    path('user/', views.UserCreateView.as_view()),
    path('user/list/', views.UserListView.as_view()),
    path('users/<int:pk>/retrive/', views.UserRetriveView.as_view()),
    path('language/', views.LanguageCreateListView.as_view()),
    path('quizess/',views.QuizCreateListView.as_view()),
    path('quizess/<int:pk>/',views.QuizRetriveUpdateDestroyView.as_view()),
    path('quiz/<int:pk>/question/',views.QuestionsCreateListView.as_view()),
    path('quiz/<int:quiz_id>/question/<int:pk>/',views.QuestionRetriveUpdateDeleteView.as_view()),
    path('question/<int:pk>/choice/',views.ChoicesCreateListView.as_view()),
    path('question/<int:question_id>/choice/<int:pk>/',views.ChoiceRetriveUpdateDestroyView.as_view()),
    path('quiz/<int:pk>/attempt/start/',views.QuizAttemptView.as_view()),
    path('quiz-attempt/',views.QuizAttemptListView.as_view()),
    path('quiz-attempt/submit/<int:pk>/',views.QuizAttemptSubmitView.as_view()),
    path('quiz-attempt/<int:pk>/selected-choice/',views.SelectedChoicesView.as_view()),
    path("attempts/<int:pk>/", views.QuizResultView.as_view())
]
