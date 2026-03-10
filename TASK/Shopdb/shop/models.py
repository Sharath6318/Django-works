from django.db import models

class Shop(models.Model):

    product_name = models.CharField(max_length=200)

    category = models.CharField(max_length=200)

    price = models.PositiveBigIntegerField()

    stock_quantity = models.PositiveIntegerField()

    brand = models.CharField(max_length=200)

    is_avilable = models.BooleanField(default=True)

    


