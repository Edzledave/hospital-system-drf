from django.shortcuts import render
from .models import Doctor

def doctor_list(request):
    # This is the "READ" operation
    doctors = Doctor.objects.all() 
    return render(request, 'appointments/doctor_list.html', {'doctors': doctors})