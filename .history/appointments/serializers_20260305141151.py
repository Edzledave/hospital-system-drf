from rest_framework import serializers
from .models import Appointment, Doctor, Patient

class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = '__all__' # This maps to every column in your ERD table