from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from appointments.views import AppointmentViewSet

# The router automatically handles GET, POST, PUT, PATCH, and DELETE
router = DefaultRouter()
router.register(r'appointments', AppointmentViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),  # Restores the Admin panel
    path('api/', include(router.urls)), # Provides the API endpoints
]