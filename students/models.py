# students/models.py
from django.db import models
from django.conf import settings

class StudentProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    roll_number = models.CharField(max_length=20, blank=True, null=True)  # add this line

    def __str__(self):
        return self.user.username
