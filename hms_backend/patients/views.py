from rest_framework import viewsets
from accounts.permissions import IsAdmin
from .models import Patient
from .serializers import PatientSerializer
class PatientViewSet(viewsets.ModelViewSet):
    queryset=Patient.objects.select_related('user').all(); serializer_class=PatientSerializer
    def get_permissions(self): return [IsAdmin()]
