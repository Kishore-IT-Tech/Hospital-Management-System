from django.db import models
from accounts.models import User
class Department(models.Model):
    name=models.CharField(max_length=120,unique=True); description=models.TextField(blank=True)
    def __str__(self): return self.name
class Doctor(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name='doctor_profile')
    department=models.ForeignKey(Department,on_delete=models.PROTECT,related_name='doctors')
    specialization=models.CharField(max_length=150); qualification=models.CharField(max_length=200,blank=True)
    experience_years=models.PositiveIntegerField(default=0); consultation_fee=models.DecimalField(max_digits=10,decimal_places=2,default=0)
    def __str__(self): return self.user.name
class DoctorAvailability(models.Model):
    doctor=models.ForeignKey(Doctor,on_delete=models.CASCADE,related_name='availability')
    day_of_week=models.PositiveSmallIntegerField(help_text='0=Monday, 6=Sunday')
    start_time=models.TimeField(); end_time=models.TimeField(); slot_duration=models.PositiveIntegerField(default=30)
    class Meta: unique_together=['doctor','day_of_week','start_time']
