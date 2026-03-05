from rest_framework import viewsets
from .models import Appointment
from .serializers import AppointmentSerializer

# This ViewSet automatically handles:
# GET (Read), POST (Create), PUT/PATCH (Update), and DELETE
class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer