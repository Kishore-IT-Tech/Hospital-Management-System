from django.db import models
from patients.models import Patient
from doctors.models import Doctor
class Appointment(models.Model):
    class Status(models.TextChoices): PENDING='PENDING','Pending'; CONFIRMED='CONFIRMED','Confirmed'; COMPLETED='COMPLETED','Completed'; CANCELLED='CANCELLED','Cancelled'
    patient=models.ForeignKey(Patient,on_delete=models.CASCADE,related_name='appointments'); doctor=models.ForeignKey(Doctor,on_delete=models.CASCADE,related_name='appointments')
    date=models.DateField(); time_slot=models.TimeField(); status=models.CharField(max_length=20,choices=Status.choices,default=Status.PENDING); reason=models.TextField(blank=True); created_via=models.CharField(max_length=12,choices=[('web','Web'),('chatbot','Chatbot')],default='web'); created_at=models.DateTimeField(auto_now_add=True)
    class Meta: constraints=[models.UniqueConstraint(fields=['doctor','date','time_slot'],name='unique_doctor_slot')]; ordering=['-date','-time_slot']
class Prescription(models.Model):
    appointment=models.OneToOneField(Appointment,on_delete=models.CASCADE,related_name='prescription'); doctor=models.ForeignKey(Doctor,on_delete=models.CASCADE); patient=models.ForeignKey(Patient,on_delete=models.CASCADE,related_name='prescriptions')
    notes=models.TextField(); medicines=models.TextField(); date=models.DateField(auto_now_add=True)
