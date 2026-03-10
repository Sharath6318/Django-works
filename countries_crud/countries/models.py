from django.db import models

class Countries(models.Model):

    name = models.CharField(max_length=200, unique=True)
    capital = models.CharField(max_length=200)
    region = models.CharField(max_length=200)
    subregion = models.CharField(max_length=200)
    population = models.PositiveBigIntegerField()
    area = models.PositiveBigIntegerField()
    currency = models.CharField(max_length = 100)
    language = models.CharField(max_length = 200)
    is_independent = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
    