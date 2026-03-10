from rest_framework import serializers

from jobs.models import Jobs

class JobsSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only = True)

    title = serializers.CharField()

    location = serializers.CharField()

    job_type = serializers.ChoiceField(choices = Jobs.JOB_TYPE_OPTIONS)

    experience = serializers.IntegerField()

    salary = serializers.IntegerField()

    skills = serializers.CharField()

    is_remote = serializers.BooleanField()

    is_active  = serializers.BooleanField()

    posted_date = serializers.DateTimeField(read_only = True)

    def validate(self, data):
        
        if data.get('salary') <= 0:

            raise serializers.ValidationError('Salary must be a positive and greater then 0')
        
        if data.get('experience') < 0:

            raise serializers.ValidationError("experience must be a poitive value")
        
        return data
    
class Userserializer(serializers.Serializer):

    username = serializers.CharField()

    password = serializers.CharField()

    email = serializers.EmailField()

    first_name = serializers.CharField()

    last_name = serializers.CharField()

