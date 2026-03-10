from rest_framework import serializers


class Shopserializser(serializers.Serializer):

    id = serializers.IntegerField(read_only = True)

    product_name = serializers.CharField()

    price = serializers.IntegerField()

    stock_quantity = serializers.IntegerField()

    brand = serializers.CharField()

    is_avilable = serializers.BooleanField()

    