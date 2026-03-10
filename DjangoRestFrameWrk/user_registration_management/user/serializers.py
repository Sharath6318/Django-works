from rest_framework import serializers

from user.models import User_db

class UserSerializer(serializers.Serializer):

    id = serializers.CharField(read_only = True)

    user_name = serializers.CharField()

    email = serializers.EmailField()

    password = serializers.CharField()

    cpassword = serializers.CharField()

    age = serializers.IntegerField()

    phone_number = serializers.CharField()

    address = serializers.CharField()

    gender = serializers.CharField()

    def validate(self, data):

        user_name = data.get('user_name')
        password = data.get('password')
        cpassword = data.get('cpassword')
        phone_number = data.get('phone_number')

        qs = User_db.objects.filter(user_name = user_name)

        if qs.exists():

            raise serializers.ValidationError("UserName already exists")
        
        if password != cpassword:

            raise serializers.ValidationError("password and confirm password not match")
        
        if not phone_number.isdigit() or len(phone_number) != 10 :

            raise serializers.ValidationError("incorrect phone number")

        
        return data
        



