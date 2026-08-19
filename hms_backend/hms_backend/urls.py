from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenRefreshView
from accounts.views import RegisterView, LoginView, UserViewSet
from doctors.views import DepartmentViewSet, DoctorViewSet, AvailabilityViewSet
from patients.views import PatientViewSet
from appointments.views import AppointmentViewSet, PrescriptionViewSet, DashboardView
from chatbot.views import ChatMessageView
from rest_framework.routers import DefaultRouter
router=DefaultRouter()
router.register('users',UserViewSet); router.register('departments',DepartmentViewSet); router.register('doctors',DoctorViewSet); router.register('availability',AvailabilityViewSet); router.register('patients',PatientViewSet); router.register('appointments',AppointmentViewSet); router.register('prescriptions',PrescriptionViewSet)
urlpatterns=[path('admin/',admin.site.urls),path('api/auth/register/',RegisterView.as_view()),path('api/auth/login/',LoginView.as_view()),path('api/auth/refresh/',TokenRefreshView.as_view()),path('api/dashboard/',DashboardView.as_view()),path('api/chatbot/message/',ChatMessageView.as_view()),path('api/',include(router.urls))]
