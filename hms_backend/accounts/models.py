from django.contrib.auth.models import AbstractUser
from django.db import models
class User(AbstractUser):
    class Role(models.TextChoices): ADMIN='ADMIN','Admin'; DOCTOR='DOCTOR','Doctor'; RECEPTIONIST='RECEPTIONIST','Receptionist'; PATIENT='PATIENT','Patient'
    username=None
    name=models.CharField(max_length=150)
    email=models.EmailField(unique=True)
    phone=models.CharField(max_length=25,blank=True)
    role=models.CharField(max_length=20,choices=Role.choices,default=Role.PATIENT)
    created_at=models.DateTimeField(auto_now_add=True)
    USERNAME_FIELD='email'; REQUIRED_FIELDS=['name']
    def __str__(self): return f'{self.name} ({self.role})'
