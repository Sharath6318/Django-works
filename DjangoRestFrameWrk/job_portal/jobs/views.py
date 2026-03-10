from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework import authentication, permissions

from rest_framework.views import APIView
from rest_framework.response import Response


from jobs.serializers import JobsSerializer, Userserializer
from jobs.models import Jobs


class JobsCreateListView(APIView):

    authentication_classes = [authentication.BasicAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):

        data = request.data

        serializer_inst = JobsSerializer(data = data)

        if serializer_inst.is_valid():

            Jobs.objects.create(**data)

            return Response(data = serializer_inst.data)
        
        else:

            return Response(data = serializer_inst.errors)
        
    def get(self, request, *args, **kwargs):

        qs = Jobs.objects.all()

        serializer_inst = JobsSerializer(qs, many = True)

        return Response(data=serializer_inst.data)
    

class JobUpdateDeleteRetrive(APIView):

    authentication_classes = [authentication.BasicAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, *args, **kwargs):

        id = kwargs.get("pk")

        qs = Jobs.objects.get(id = id)

        serializer_inst = JobsSerializer(qs)

        return Response(data=serializer_inst.data)
    
    def put(self, request, *args, **kwargs):

        id = kwargs.get("pk")

        serializer_inst = JobsSerializer(data = request.data)

        if serializer_inst.is_valid():

            cleaned_data = serializer_inst.validated_data

            Jobs.objects.filter(id = id).update(**cleaned_data)

            return Response(data = serializer_inst.data)
        
        else:

            return Response(data = serializer_inst.errors)


    def delete(self, request, *args, **kwargs):

        id = kwargs.get("pk")

        Jobs.objects.get(id = id).delete()

        return Response(data={"message" : "deleted"})
    
class SignUpview(APIView):

    def post(self, request, *args, **kwargs):

        serializer_inst = Userserializer(data = request.data)

        if serializer_inst.is_valid():

            cleaned_data = serializer_inst.validated_data

            User.objects.create_user(**cleaned_data)

            return Response(serializer_inst.data)
        
        else:

            return Response(serializer_inst.errors)
    



