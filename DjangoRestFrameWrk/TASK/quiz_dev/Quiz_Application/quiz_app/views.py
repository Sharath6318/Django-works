from django.shortcuts import render
from django.utils import timezone

from rest_framework.generics import CreateAPIView, ListAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView,RetrieveUpdateDestroyAPIView
from rest_framework import authentication, permissions
from rest_framework import serializers
from rest_framework.exceptions import NotFound
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework import status

from quiz_app.serializers import UserSerializer,ProgrammingLanguageSerializer, QuizSerializer, QuestionSerializer,ChoiceSerializer, SelectedChoiceSerializser, QuizResultSerializer, QuizAttemptSerializer
from quiz_app.models import User, ProgrammingLanguage, Quiz, Question, Choice, QuizAttempt
from quiz_app.permissions import IsOwner
from quiz_app.score_calculation import calculate_score

class UserCreateView(CreateAPIView):

    serializer_class = UserSerializer


class UserListView(ListAPIView):

    serializer_class = UserSerializer

    queryset = User.objects.all()
    
    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsOwner]

class UserRetriveView(RetrieveAPIView):

    serializer_class = UserSerializer

    queryset = User.objects.all()

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsOwner]

class LanguageCreateListView(CreateAPIView, ListAPIView):

    serializer_class = ProgrammingLanguageSerializer

    queryset = ProgrammingLanguage.objects.all()

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsOwner]

    # def get_queryset(self):
    #     return ProgrammingLanguage.objects.filter(owner = self.request.user)

class LanguageRetriveUpdateDestroyView(UpdateAPIView, RetrieveAPIView, DestroyAPIView):

    serializer_class = ProgrammingLanguageSerializer

    queryset = ProgrammingLanguage.objects.all()

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsOwner]


class QuizCreateListView(CreateAPIView, ListAPIView):

    serializer_class = QuizSerializer

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Quiz.objects.filter(owner = self.request.user)
    
    def perform_create(self, serializer):

        language = serializer.validated_data.get('programming_language')

        serializer.save(programming_language = language, owner = self.request.user)


class QuizRetriveUpdateDestroyView(RetrieveAPIView, UpdateAPIView, DestroyAPIView):
    
    serializer_class = QuizSerializer

    queryset = Quiz.objects.all()

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsOwner]

class QuestionsCreateListView(CreateAPIView, ListAPIView):

    serializer_class = QuestionSerializer

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsOwner]

    def get_queryset(self):

        id = self.kwargs.get('pk')

        quiz_inst = Quiz.objects.get(id = id)

        return Question.objects.filter(quiz = quiz_inst)

    def perform_create(self, serializer):

        id = self.kwargs.get('pk')

        quiz_inst = Quiz.objects.get(id = id)

        return serializer.save(quiz = quiz_inst)
    

class QuestionRetriveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    serializer_class = QuestionSerializer

    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        quiz_id = self.kwargs.get('quiz_id')
        return Question.objects.filter(
            quiz = quiz_id,
            quiz__owner = self.request.user   
        )

class ChoicesCreateListView(CreateAPIView, ListAPIView):

    serializer_class = ChoiceSerializer

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsOwner]

    def get_queryset(self):

        question = self.kwargs.get('pk')

        valid_choice = Choice.objects.filter(question = question)

        return valid_choice


    def perform_create(self, serializer):

        question_obj = self.kwargs.get('pk')

        serializer.save(question_id = question_obj)

class ChoiceRetriveUpdateDestroyView(RetrieveUpdateDestroyAPIView):

    serializer_class = ChoiceSerializer

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        
        question_id = self.kwargs.get('question_id')

        choice_id = self.kwargs.get('pk')

        return Choice.objects.filter(
            question__id = question_id,
            id = choice_id,
            question__quiz__owner = self.request.user
            )

class QuizAttemptListView(ListAPIView):

    serializer_class = QuizAttemptSerializer

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):

        return QuizAttempt.objects.filter(user = self.request.user)
    
class QuizAttemptView(CreateAPIView):

    serializer_class = QuizAttemptSerializer

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):   

        quiz_id = self.kwargs.get('pk')

        quiz = Quiz.objects.filter(id = quiz_id).first()

        if not quiz:

            raise NotFound("Quiz Does Not Exist")

        if QuizAttempt.objects.filter(user = self.request.user,
                                      quiz = quiz, 
                                      is_completed = False
                                    ).exists():
            
            raise serializers.ValidationError("You already have an active attempt for this quiz")
        
        serializer.save(user = self.request.user, quiz = quiz)


class QuizAttemptSubmitView(UpdateAPIView):
    
    serializer_class = QuizAttemptSerializer

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):

        attempt_id = self.kwargs.get('pk')

        return QuizAttempt.objects.filter(id = attempt_id, user = self.request.user, is_completed = False)

    def perform_update(self, serializer):

        # attempt = QuizAttempt.objects.get(
        #     id=self.kwargs['pk'],
        #     user=self.request.user,
        #     is_completed=False
        # )

        attempt = self.get_object()

        score = calculate_score(attempt)

        print(score)
        
        serializer.save(end_time=timezone.now(), is_completed=True, score = score)


class SelectedChoicesView(CreateAPIView):

    serializer_class = SelectedChoiceSerializser

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def create(self, request, *args, **kwargs):

        attempt = QuizAttempt.objects.get(
            id=self.kwargs.get("pk"),
            user=request.user,
            is_completed=False  
        )

        serializer = self.get_serializer(data=request.data, many=True)

        serializer.is_valid(raise_exception=True)

        for item in serializer.validated_data:

            if item["question"].quiz != attempt.quiz:

                raise ValidationError("Question does not belong to this quiz")

        serializer.save(attempt=attempt)

        return Response(serializer.data, status=status.HTTP_201_CREATED)
    

class QuizResultView(RetrieveAPIView):

        serializer_class = QuizResultSerializer

        authentication_classes = [authentication.TokenAuthentication]
        
        permission_classes = [permissions.IsAuthenticated]

        def get_queryset(self):

            return QuizAttempt.objects.filter(

                user=self.request.user,
                    
                is_completed=True
    )










    
# class SelectedChoicesView(CreateAPIView):

#     serializer_class = SelectedChoiceSerializser

#     authentication_classes = [authentication.TokenAuthentication]

#     permission_classes = [permissions.IsAuthenticated]

#     def perform_create(self, serializer):

#         attempt = QuizAttempt.objects.get(
#             id = self.kwargs.get('pk'),
#             user=self.request.user,
#             is_completed=False
#         )

#         question_id = serializer.validated_data.get('question')
#         choice_id = serializer.validated_data.get('choice')

#         if question_id.quiz != attempt.quiz:
#             raise ValidationError("Question does not belong to this quiz")

#         serializer.save(attempt = attempt, question = question_id, choice = choice_id)