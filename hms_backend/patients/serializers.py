from rest_framework import serializers
from .models import Patient
class PatientSerializer(serializers.ModelSerializer):
    name=serializers.CharField(source='user.name',read_only=True); email=serializers.EmailField(source='user.email',read_only=True)
    class Meta: model=Patient; fields=['id','user','name','email','dob','gender','address','blood_group']; read_only_fields=['user']
