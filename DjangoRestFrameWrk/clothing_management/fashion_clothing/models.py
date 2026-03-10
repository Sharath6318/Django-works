from django.db import models

class Clothing(models.Model):

    name = models.CharField(max_length=200)

    category = models.CharField(max_length=200)

    sub_category = models.CharField(max_length=100, blank=True)

    size = models.CharField(max_length=10)

    color = models.CharField(max_length=50)

    price = models.DecimalField(max_digits=10, decimal_places=2)

    stock = models.PositiveIntegerField()

    brand = models.CharField(max_length=100)

    is_available = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)




