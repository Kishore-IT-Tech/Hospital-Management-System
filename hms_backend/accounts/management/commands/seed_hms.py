from django.core.management.base import BaseCommand
from accounts.models import User
from doctors.models import Department,Doctor,DoctorAvailability
from patients.models import Patient
class Command(BaseCommand):
    help='Creates demo HMS accounts and doctors.'
    def handle(self,*a,**k):
        cardio,_=Department.objects.get_or_create(name='Cardiology',defaults={'description':'Heart and vascular care'})
        general,_=Department.objects.get_or_create(name='General Medicine',defaults={'description':'Primary medical care'})
        pedi,_=Department.objects.get_or_create(name='Pediatrics',defaults={'description':'Child healthcare'})
        specs=[('doctor@hms.local','Dr. Priya Sharma',cardio,'Cardiologist',12),('doctor2@hms.local','Dr. Arjun Mehta',general,'General Physician',9),('doctor3@hms.local','Dr. Neha Singh',pedi,'Pediatrician',8)]
        for email,name,dept,special,years in specs:
            u,_=User.objects.get_or_create(email=email,defaults={'name':name,'role':'DOCTOR','phone':'9000000001'})
            u.role='DOCTOR'; u.name=name; u.set_password('Demo@123'); u.save()
            d,_=Doctor.objects.get_or_create(user=u,defaults={'department':dept,'specialization':special,'qualification':'MBBS, MD','experience_years':years,'consultation_fee':700})
            for day in range(0,6): DoctorAvailability.objects.get_or_create(doctor=d,day_of_week=day,start_time='09:00',defaults={'end_time':'17:00','slot_duration':30})
        for email,name,role in [('admin@hms.local','System Admin','ADMIN'),('reception@hms.local','Riya Reception','RECEPTIONIST'),('patient@hms.local','Aman Patient','PATIENT')]:
            u,_=User.objects.get_or_create(email=email,defaults={'name':name,'role':role,'phone':'9000000002'})
            u.name=name; u.role=role; u.set_password('Demo@123'); u.is_staff=(role=='ADMIN'); u.save()
            if role=='PATIENT': Patient.objects.get_or_create(user=u,defaults={'gender':'Male','blood_group':'O+'})
        self.stdout.write(self.style.SUCCESS('Demo data created. Password for all users: Demo@123'))
