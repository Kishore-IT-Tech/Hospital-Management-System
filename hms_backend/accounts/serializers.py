from rest_framework import serializers
from .models import User
class UserSerializer(serializers.ModelSerializer):
    class Meta: model=User; fields=['id','name','email','phone','role','created_at']; read_only_fields=['id','created_at']
class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True,min_length=8)
    class Meta: model=User; fields=['name','email','password','phone','role']
    def validate_role(self,v):
        if v != User.Role.PATIENT: raise serializers.ValidationError('Public registration is limited to patients.')
        return v
    def create(self,d): return User.objects.create_user(**d)
