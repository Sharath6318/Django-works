from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response

from user.models import User_db
from user.serializers import UserSerializer

class UserListCreateView(APIView):

    def post(self, request, *args, **kwargs):

        serializer_inst = UserSerializer(data = request.data)

        if serializer_inst.is_valid():

            cleaned_data = serializer_inst.validated_data

            User_db.objects.create(**cleaned_data)

            return Response(data = serializer_inst.data)
        
        else:

            return Response(data=serializer_inst.errors)
        
    def get(self, request, *args, **kwargs):

        qs = User_db.objects.all()

        serializer_inst = UserSerializer(qs, many = True)

        return Response(data=serializer_inst.data)
    

class UserRetriveUpdateDeleteView(APIView):

    def get(self, request, *args, **kwargs):

        id = kwargs.get('pk')

        qs = User_db.objects.get(id = id)

        serializer_inst = UserSerializer(qs)

        return Response(data = serializer_inst.data)
    
    def put(self, request, *args, **kwargs):

        id = kwargs.get('pk')

        serialier_inst = UserSerializer(data = request.data)

        if serialier_inst.is_valid():

            cleaned_data = serialier_inst.validated_data

            User_db.objects.filter(id = id).update(**cleaned_data)

            return Response(data=serialier_inst.data)
        
        else:

            return Response(data = serialier_inst.errors)
        
    def delete(self, request, *args, **kwargs):

        id = kwargs.get('pk')

        qs = User_db.objects.get(id = id).delete()

        return Response({"message" : "User deleted"})
        
        
        
        





