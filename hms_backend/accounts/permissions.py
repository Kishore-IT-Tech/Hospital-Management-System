from rest_framework.permissions import BasePermission
class IsAdmin(BasePermission):
    def has_permission(self,r,v): return bool(r.user.is_authenticated and r.user.role=='ADMIN')
class HasRole(BasePermission):
    roles=[]
    def has_permission(self,r,v): return bool(r.user.is_authenticated and r.user.role in self.roles)
class IsDoctor(HasRole): roles=['DOCTOR']
class IsReceptionist(HasRole): roles=['RECEPTIONIST']
