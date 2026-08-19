from rest_framework import serializers
from .models import Appointment,Prescription
class AppointmentSerializer(serializers.ModelSerializer):
    doctor_name=serializers.CharField(source='doctor.user.name',read_only=True); patient_name=serializers.CharField(source='patient.user.name',read_only=True); department=serializers.CharField(source='doctor.department.name',read_only=True)
    class Meta: model=Appointment; fields=['id','patient','patient_name','doctor','doctor_name','department','date','time_slot','status','reason','created_via','created_at']; read_only_fields=['created_at','created_via']
    def validate(self,a):
        if a.get('date') and a['date'] < __import__('datetime').date.today(): raise serializers.ValidationError('Appointment date cannot be in the past.')
        return a
class PrescriptionSerializer(serializers.ModelSerializer):
    doctor_name=serializers.CharField(source='doctor.user.name',read_only=True)
    class Meta: model=Prescription; fields=['id','appointment','doctor','doctor_name','patient','notes','medicines','date']; read_only_fields=['doctor','patient','date']
