from django.db import models

class Hospital(models.Model):

    name = models.CharField(max_length=200, unique=True)

    location = models.CharField(max_length=200)

    department = models.CharField(max_length=200)

    docotor_incharge = models.CharField(max_length=200)

    total_bed = models.PositiveIntegerField()

    avilable_bed = models.PositiveIntegerField()

    contact_number = models.PositiveBigIntegerField()

    is_emergency = models.BooleanField(default=False)


    def __str__(self):
        return self.name


