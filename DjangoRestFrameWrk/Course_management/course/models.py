from django.db import models

class CourseDb(models.Model):

    title = models.CharField(max_length= 200, unique=True)

    duration = models.PositiveIntegerField()

    fee = models.PositiveIntegerField()

    level = models.CharField(max_length=200)

    


