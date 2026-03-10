from rest_framework import serializers

class ClothingSerilizer(serializers.Serializer):

    id = serializers.IntegerField(read_only = True)

    name = serializers.CharField()

    category = serializers.CharField()

    sub_category = serializers.CharField()

    size = serializers.CharField()

    color = serializers.CharField()

    price = serializers.DecimalField(max_digits=10, decimal_places=2)

    stock = serializers.IntegerField()

    brand = serializers.CharField()

    is_available = serializers.BooleanField()

    created_at = serializers.DateTimeField(read_only = True)

class UserSerializer(serializers.Serializer):

    username = serializers.CharField()

    password = serializers.CharField()

    email = serializers.EmailField()

    first_name = serializers.CharField()

    last_name = serializers.CharField()

