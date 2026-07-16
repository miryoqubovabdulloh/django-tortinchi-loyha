from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    phone_number = models.CharField(max_length=14)
    
    def __str__(self):
        return f'{self.phone_number}'