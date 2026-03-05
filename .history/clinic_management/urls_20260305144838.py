from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from appointments.views import AppointmentViewSet

# This is for DRF
router = DefaultRouter()
router.register(r'appointments', AppointmentViewSet)

urlpatterns = [
    # 1. This is the Admin Door (What was missing)
    path('admin/', admin.site.urls), 
    
    # 2. This is the API Door
    path('api/', include(router.urls)), 
]