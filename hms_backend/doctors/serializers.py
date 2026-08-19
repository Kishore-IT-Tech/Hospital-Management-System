from rest_framework import serializers
from .models import Department,Doctor,DoctorAvailability
class DepartmentSerializer(serializers.ModelSerializer):
    class Meta: model=Department; fields='__all__'
class DoctorSerializer(serializers.ModelSerializer):
    name=serializers.CharField(source='user.name',read_only=True); email=serializers.EmailField(source='user.email',read_only=True); department_name=serializers.CharField(source='department.name',read_only=True)
    class Meta: model=Doctor; fields=['id','user','name','email','department','department_name','specialization','qualification','experience_years','consultation_fee']
class AvailabilitySerializer(serializers.ModelSerializer):
    doctor_name=serializers.CharField(source='doctor.user.name',read_only=True)
    class Meta: model=DoctorAvailability; fields=['id','doctor','doctor_name','day_of_week','start_time','end_time','slot_duration']
