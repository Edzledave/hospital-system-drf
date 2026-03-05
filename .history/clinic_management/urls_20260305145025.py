from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from appointments.views import AppointmentViewSet

# The router automatically handles CRUD (Create, Read, Update, Delete)
router = DefaultRouter()
router.register(r'appointments', AppointmentViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),  # Fixes your 404 for /admin/
    path('api/', include(router.urls)), # Sets up your API endpoints
]