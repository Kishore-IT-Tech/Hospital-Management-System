from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from accounts.permissions import IsAdmin
from .models import Department,Doctor,DoctorAvailability
from .serializers import DepartmentSerializer,DoctorSerializer,AvailabilitySerializer
class DepartmentViewSet(viewsets.ModelViewSet):
    queryset=Department.objects.all(); serializer_class=DepartmentSerializer
    def get_permissions(self): return [IsAdmin()] if self.request.method not in ('GET','HEAD','OPTIONS') else [IsAuthenticated()]
class DoctorViewSet(viewsets.ModelViewSet):
    serializer_class=DoctorSerializer
    def get_queryset(self):
        q=Doctor.objects.select_related('user','department').all(); d=self.request.query_params.get('department'); s=self.request.query_params.get('search')
        if d: q=q.filter(department_id=d)
        if s: q=q.filter(specialization__icontains=s)
        return q
    def get_permissions(self): return [IsAdmin()] if self.request.method not in ('GET','HEAD','OPTIONS') else [IsAuthenticated()]
class AvailabilityViewSet(viewsets.ModelViewSet):
    serializer_class=AvailabilitySerializer; queryset=DoctorAvailability.objects.select_related('doctor__user').all()
    def get_queryset(self):
        q=super().get_queryset(); doc=self.request.query_params.get('doctor'); return q.filter(doctor_id=doc) if doc else q
    def get_permissions(self):
        if self.request.method in ('GET','HEAD','OPTIONS'): return [IsAuthenticated()]
        from accounts.permissions import IsDoctor
        return [IsDoctor()]
    def perform_create(self,s):
        if self.request.user.role=='DOCTOR': s.save(doctor=self.request.user.doctor_profile)
        else: s.save()
