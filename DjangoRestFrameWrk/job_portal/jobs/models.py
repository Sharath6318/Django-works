from django.db import models


class Jobs(models.Model):

    title = models.CharField(max_length=200)

    company = models.CharField(max_length=200)

    location = models.CharField(max_length=200)

    JOB_TYPE_OPTIONS = (
        ("full_time", "full_time"),
        ("part_time", "part_time"),
        ("internship", "internship"),
        ("remote", "remote")
    )

    job_type = models.CharField(max_length=200, choices=JOB_TYPE_OPTIONS, default="full_time")

    experience = models.PositiveIntegerField()

    salary = models.PositiveBigIntegerField()

    skills = models.CharField(max_length=200)

    is_remote = models.BooleanField()

    is_active = models.BooleanField()

    posted_data = models.DateTimeField(auto_now_add=True)


