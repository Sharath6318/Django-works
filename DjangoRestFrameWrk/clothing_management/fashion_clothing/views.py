from django.shortcuts import render
from django.contrib.auth.models import User

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication, permissions

from fashion_clothing.serializers import ClothingSerilizer, UserSerializer
from fashion_clothing.models import Clothing

class SignUpView(APIView):

    def post(self, request, *args, **kwargs):

        serialzer_inst = UserSerializer(data = request.data)

        if serialzer_inst.is_valid():

            cleaned_data = serialzer_inst.validated_data

            User.objects.create_user(**cleaned_data)

            return Response(data = serialzer_inst.data)
        
        else:

            return Response(data = serialzer_inst.errors)
        
class ClothesCreateListView(APIView):

    authentication_classes = [authentication.BasicAuthentication]
    permission_classes = [permissions.IsAuthenticated]

        
    def post(self, request, *args, **kwargs):

        serializer_inst = ClothingSerilizer(data = request.data)

        if serializer_inst.is_valid():

            cleaned_data = serializer_inst.validated_data

            Clothing.objects.create(**cleaned_data)

            return Response(data = serializer_inst.data)
        
        else:

            return Response(data = serializer_inst.errors)
        
    def get(self, request, *args, **kwargs):

        qs = Clothing.objects.all()

        serializer_inst = ClothingSerilizer(qs, many = True)

        return Response(serializer_inst.data)
    
class ClothRetriveUpdateDeleteView(APIView):

    authentication_classes = [authentication.BasicAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, *args, **kwargs):

        id = kwargs.get('pk')

        qs = Clothing.objects.get(id = id)

        serializer_inst = ClothingSerilizer(qs)

        return Response(serializer_inst.data)
    
    def put(self, request, *args, **kwargs):

        id = kwargs.get('pk')

        serializer_inst = ClothingSerilizer(data = request.data)

        if serializer_inst.is_valid():

            cleaned_data = serializer_inst.validated_data

            Clothing.objects.filter(id = id).update(**cleaned_data)

            return Response(data = serializer_inst.data)
        
        else:

            return Response(data = serializer_inst.errors)
        

    def delete(self, request, *args, **kwargs):

        id = kwargs.get('pk')

        Clothing.objects.get(id = id).delete()

        return Response({"message" : "Deleted"})



