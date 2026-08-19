from django.db import models
from accounts.models import User
class Patient(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name='patient_profile')
    dob=models.DateField(null=True,blank=True); gender=models.CharField(max_length=20,blank=True); address=models.TextField(blank=True); blood_group=models.CharField(max_length=5,blank=True)
    def __str__(self): return self.user.name
