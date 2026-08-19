from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User
@admin.register(User)
class UAdmin(UserAdmin):
    model=User; list_display=['email','name','role']; ordering=['email']; fieldsets=((None,{'fields':('email','password')}),('Profile',{'fields':('name','phone','role')}),('Permissions',{'fields':('is_active','is_staff','is_superuser','groups','user_permissions')})); add_fieldsets=((None,{'fields':('email','name','role','password1','password2')}),); search_fields=['email','name']
