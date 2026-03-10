from django.db import models

class User_db(models.Model):

    user_name = models.CharField(max_length=200)

    email = models.EmailField()

    password = models.CharField(max_length=128)

    cpassword = models.CharField(max_length=128)

    age = models.PositiveIntegerField()

    phone_number = models.CharField(max_length=15)

    address = models.TextField(blank=True)

    GENDER_CHOICES = (
        ('male', 'male'),
        ('female', 'female'),
        ('other', 'other')
    )

    gender = models.CharField(max_length=100, choices=GENDER_CHOICES, default='male', blank=True)


    









