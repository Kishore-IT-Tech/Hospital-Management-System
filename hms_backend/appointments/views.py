from rest_framework import viewsets, generics
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Sum
from .models import Appointment,Prescription
from .serializers import AppointmentSerializer,PrescriptionSerializer
class AppointmentViewSet(viewsets.ModelViewSet):
    serializer_class=AppointmentSerializer
    def get_queryset(self):
        u=self.request.user; q=Appointment.objects.select_related('doctor__user','doctor__department','patient__user')
        if u.role=='PATIENT': return q.filter(patient__user=u)
        if u.role=='DOCTOR': return q.filter(doctor__user=u)
        return q
    def perform_create(self,s):
        u=self.request.user
        if u.role=='PATIENT': s.save(patient=u.patient_profile,created_via='web')
        else: s.save()
    def perform_update(self,s):
        u=self.request.user; obj=self.get_object()
        if u.role=='PATIENT' and obj.patient.user_id==u.id and set(s.validated_data)-{'status'}: s.save()
        elif u.role in ('ADMIN','RECEPTIONIST') or (u.role=='DOCTOR' and obj.doctor.user_id==u.id): s.save()
        else: from rest_framework.exceptions import PermissionDenied; raise PermissionDenied()
class PrescriptionViewSet(viewsets.ModelViewSet):
    serializer_class=PrescriptionSerializer
    def get_queryset(self):
        u=self.request.user; q=Prescription.objects.select_related('doctor__user','patient__user')
        if u.role=='PATIENT': return q.filter(patient__user=u)
        if u.role=='DOCTOR': return q.filter(doctor__user=u)
        return q
    def perform_create(self,s):
        if self.request.user.role!='DOCTOR': from rest_framework.exceptions import PermissionDenied; raise PermissionDenied('Only doctors can prescribe.')
        ap=s.validated_data['appointment']
        if ap.doctor.user_id!=self.request.user.id: from rest_framework.exceptions import PermissionDenied; raise PermissionDenied()
        s.save(doctor=ap.doctor,patient=ap.patient)
class DashboardView(generics.GenericAPIView):
    def get(self,r):
        u=r.user; q=Appointment.objects.all()
        if u.role=='DOCTOR': q=q.filter(doctor__user=u)
        elif u.role=='PATIENT': q=q.filter(patient__user=u)
        data={'appointments':q.count(),'pending':q.filter(status='PENDING').count(),'confirmed':q.filter(status='CONFIRMED').count(),'completed':q.filter(status='COMPLETED').count()}
        if u.role=='ADMIN': data.update({'patients':__import__('patients.models',fromlist=['Patient']).Patient.objects.count(),'doctors':__import__('doctors.models',fromlist=['Doctor']).Doctor.objects.count(),'revenue':str(q.filter(status='COMPLETED').aggregate(total=Sum('doctor__consultation_fee'))['total'] or 0)})
        return Response(data)
