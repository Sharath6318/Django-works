
from rest_framework import serializers

from quiz_app.models import User, ProgrammingLanguage, Quiz, Question, Choice, QuizResponse, QuizResult, QuizAttempt

class UserSerializer(serializers.ModelSerializer):

    class Meta:

        model = User

        fields = ['id', 'username', "email", 'phone', 'password']

        extra_kwargs = {
            "password" : {'write_only' : True}
        }

    def create(self, validated_data):

        return User.objects.create_user(**validated_data)
    


class ProgrammingLanguageSerializer(serializers.ModelSerializer):

    class Meta:

        model = ProgrammingLanguage

        fields = "__all__"

        read_only_fields = ['id', 'created_by', 'updated_at']
        


class QuizSerializer(serializers.ModelSerializer):
    
    questions = serializers.SerializerMethodField(read_only = True)

    class Meta:

        model = Quiz
        fields = "__all__"
        read_only_fields = ['id', 'owner']


    def get_questions(self, object):

        quiz_obj = Question.objects.filter(quiz = object)

        serializer_inst = QuestionSerializer(quiz_obj, many = True)

        return serializer_inst.data

class QuestionSerializer(serializers.ModelSerializer):

    choices = serializers.SerializerMethodField(read_only = True)

    quiz = serializers.StringRelatedField(read_only = True)

    selected_choice = serializers.SerializerMethodField(read_only = True)

    class Meta:

        model = Question
        fields = "__all__"
        read_only_fields = ['id', 'quiz']

    def get_choices(self, object):

        choice_obj = Choice.objects.filter(question = object)

        choice_inst = ChoiceSerializer(choice_obj, many = True)

        return choice_inst.data
    
    def get_selected_choice(self, object):

        selected_choice_obj = QuizResponse.objects.filter(question = object)

        serializer_inst = SelectedChoiceSerializser(selected_choice_obj, many = True)

        return serializer_inst.data


class ChoiceSerializer(serializers.ModelSerializer):

    class Meta:

        model = Choice
        fields = "__all__"
        read_only_fields = ['id', 'question']



class QuizAttemptSerializer(serializers.ModelSerializer):

    quiz = serializers.StringRelatedField(read_only = True)

    class Meta:

        model = QuizAttempt

        fields = "__all__"
        
        read_only_fields = ['id','user', 'quiz', 'score','start_time','end_time', 'is_completed']


class SelectedChoiceSerializser(serializers.ModelSerializer):

    class Meta:

        model = QuizResponse

        fields = "__all__"

        read_only_fields = ['id','attempt']


class QuizResponseSerializer(serializers.ModelSerializer):

    class Meta:

        model = QuizResponse
        fields = "__all__"
        read_only_fields = ['attempt', 'question', 'choice']


class QuizResultSerializer(serializers.ModelSerializer):

    total_questions = serializers.SerializerMethodField()

    total_answered = serializers.SerializerMethodField()

    percentage = serializers.SerializerMethodField()

    expired = serializers.BooleanField(source="is_expired", read_only=True)

    class Meta:

        model = QuizResult

        fields = [
            "id",
            "quiz",
            "score",
            "total_questions",
            "total_answered",
            "percentage",
            "is_completed",
            "expired",
            "start_time",
            "end_time"
        ]

    def get_total_questions(self, obj):

        return obj.quiz.questions.count()

    def get_total_answered(self, obj):

        return obj.responses.count()

    def get_percentage(self, obj):

        total = obj.quiz.questions.count()

        if total == 0:

            return 0
        
        return round((obj.score / total) * 100, 2)