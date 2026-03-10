from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response

from shop.models import Shop
from shop.serializers import Shopserializser

class ProductsCreateListView(APIView):

    def post(self, request, *args, **kwargs):

        shop_inst = Shopserializser(data = request.data)

        if shop_inst.is_valid():

            cleaned_data = shop_inst.validated_data

            Shop.objects.create(**cleaned_data)

            return Response(data = shop_inst.data)
        
        else:

            return Response(data = shop_inst.errors)
        

    def get(self, request, *args, **kwargs):

        qs = Shop.objects.all()

        shop_inst = Shopserializser(qs, many = True)

        return Response(data = shop_inst.data)
    

class ProductRetriveUpdateDeleteView(APIView):

    def get(self, request, *args, **kwargs):

        id = kwargs.get('pk')

        qs = Shop.objects.get(id = id)

        shop_inst = Shopserializser(qs)

        return Response(data = shop_inst.data)
    
    def put(self, request, *args, **kwargs):

        id = kwargs.get('pk')

        shop_inst = Shopserializser(data = request.data)

        if shop_inst.is_valid():

            cleaned_data = shop_inst.validated_data

            Shop.objects.filter(id = id).update(**cleaned_data)

            return Response(data = shop_inst.data)
        
        else:

            return Response(data=shop_inst.errors)
        

    def delete(self, request, *args, **kwargs):

        id = kwargs.get('pk')

        Shop.objects.get(id = id).delete()

        return Response({'messge' : 'Product Deleted'})



        
    
