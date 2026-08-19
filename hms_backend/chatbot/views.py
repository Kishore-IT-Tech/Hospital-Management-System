import os, re
from datetime import date, datetime, timedelta
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import PermissionDenied
from doctors.models import Doctor,DoctorAvailability
from appointments.models import Appointment
from .models import ChatLog
class ChatMessageView(APIView):
    def post(self,r):
        if r.user.role!='PATIENT': raise PermissionDenied('Chatbot is available to patients.')
        msg=r.data.get('message','').strip()
        if not msg: return Response({'detail':'Message is required.'},400)
        patient=r.user.patient_profile; doctors=Doctor.objects.select_related('user','department').all()
        context='Doctors: '+ '; '.join(f'{d.user.name}, {d.department.name}, {d.specialization}' for d in doctors)
        recent=list(ChatLog.objects.filter(patient=patient).order_by('-timestamp')[:6])
        history='\n'.join(f'Patient: {x.message}\nAssistant: {x.response}' for x in reversed(recent))
        reply=self._gemini(msg,context,history)
        booking=self._try_booking(msg,patient,doctors)
        if booking: reply += f"\n\nYour appointment with {booking.doctor.user.name} is booked for {booking.date} at {booking.time_slot.strftime('%H:%M')}."
        ChatLog.objects.create(patient=patient,message=msg,response=reply)
        return Response({'reply':reply,'appointment_id':booking.id if booking else None})
    def _gemini(self,msg,context,history):
        key=os.getenv('GEMINI_API_KEY','')
        if not key: return 'I can help you find a department or book an appointment. Please describe your symptoms and preferred date/time. (AI reply is unavailable until the administrator configures GEMINI_API_KEY.)'
        try:
            import google.generativeai as genai
            genai.configure(api_key=key); model=genai.GenerativeModel('gemini-1.5-flash')
            prompt=f'''You are a safe hospital assistant. Do not diagnose emergencies; tell users with urgent symptoms to seek emergency care. Recommend a department, availability, or booking steps concisely. {context}\nConversation:\n{history}\nPatient: {msg}'''
            return model.generate_content(prompt).text
        except Exception: return 'I’m temporarily unable to reach the AI service. I can still help you book if you provide a department or doctor, YYYY-MM-DD date, and HH:MM time.'
    def _try_booking(self,msg,p,doctors):
        m=re.search(r'(?:book|confirm).{0,100}?(20\d{2}-\d{2}-\d{2}).{0,30}?(\d{1,2}:\d{2})',msg,re.I)
        if not m: return None
        target=next((d for d in doctors if d.user.name.lower() in msg.lower() or d.department.name.lower() in msg.lower()),None)
        if not target: return None
        try:
            d=date.fromisoformat(m.group(1)); t=datetime.strptime(m.group(2),'%H:%M').time()
            if d<date.today(): return None
            return Appointment.objects.create(patient=p,doctor=target,date=d,time_slot=t,reason='Booked via chatbot',created_via='chatbot',status='PENDING')
        except Exception: return None
