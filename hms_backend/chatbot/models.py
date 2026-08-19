from django.db import models
from patients.models import Patient
class ChatLog(models.Model):
    patient=models.ForeignKey(Patient,on_delete=models.CASCADE,related_name='chat_logs'); message=models.TextField(); response=models.TextField(); timestamp=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=['timestamp']
