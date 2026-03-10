from django.shortcuts import render
from django.contrib.auth.models import User

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import serializers
from rest_framework import authentication, permissions

from motorhub.serializers import UserSerializer, Vehicleserializer
from motorhub.models import Vehicle

class SignUpView(APIView):

    def post(self, request, *args, **kwargs):

        serializer_inst = UserSerializer(data = request.data)

        if serializer_inst.is_valid():

            cleaned_Data = serializer_inst.validated_data

            User.objects.create_user(**cleaned_Data)

            return Response(data = serializer_inst.data)
        
        else:

            return Response(data = serializer_inst.errors)
        
class VehicleListCreateListView(APIView):

    authentication_classes = [authentication.BasicAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):

        serializer_inst = Vehicleserializer(data = request.data)

        if serializer_inst.is_valid():

            serializer_inst.save(owner = request.user)

            return Response(data = serializer_inst.data)
        
        else:

            return Response(data=serializer_inst.errors)

    def get(self, request, *args, **kwargs):

        user = request.user

        qs = Vehicle.objects.filter(owner = user)

        serializer_inst = Vehicleserializer(qs, many = True)

        return Response(data=serializer_inst.data)
    
class RetriveUpdateDeleteView(APIView):
        
    authentication_classes = [authentication.BasicAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, *args, **kwargs):

        id = kwargs.get("pk")

        task_object = Vehicle.objects.get(id = id)

        if task_object.owner != request.user:

            raise serializers.ValidationError("onwer permission required")

        serializer_inst = Vehicleserializer(task_object)

        return Response(data = serializer_inst.data)
    
    def put(self, request, *args, **kwargs):

        id = kwargs.get('pk')

        data = request.data

        vehicle_object = Vehicle.objects.get(id = id)

        serializer_inst = Vehicleserializer(data = data, instance = vehicle_object)

        if vehicle_object.owner != request.user:

            raise serializers.ValidationError("onwer permission rerquired")

        if serializer_inst.is_valid():

            serializer_inst.save()

            return Response(data = serializer_inst.data)
        
        else:

            return Response(data=serializer_inst.errors)
        

    def delete(self, request, *args, **kwargs):

        id = kwargs.get('pk')

        vehicle_object = Vehicle.objects.get(id = id)

        if vehicle_object.owner != request.user:

            raise serializers.ValidationError("onwer permission required")
        
        else:

            vehicle_object.delete()

            return Response(data = {"message" : "deleted"})


            
        

        
    




            
        
