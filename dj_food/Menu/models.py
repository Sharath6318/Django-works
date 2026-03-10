from django.db import models

class Food(models.Model):

    title = models.CharField(max_length=200)
    price = models.PositiveIntegerField()
    MEAL_TYPE_OPTIONS = (
        ("breakfast", "breakfast"),
        ("lanch", "lanch"),
        ("snack", "snack"),
        ("dinner", "dinner")
    )
    meal_type = models.CharField(max_length=200, choices=MEAL_TYPE_OPTIONS, default="dinner")
    cuisine = models.CharField(max_length=200)
    CATEGORY_OPTIONS = (
        ("veg", "veg"),
        ("non veg", "non veg")
    )
    category = models.CharField(max_length=200, choices=CATEGORY_OPTIONS, default="veg")
