from rest_framework.viewsets import ModelViewSet

from AccountApp.models import Doctor, Patient, Specialty
from .models import Appointment
from .serializers import (
    AppointmentSerializer,
    DoctorSerializer,
    PatientSerializer,
    SpecialtySerializer,
)


class DoctorViewSet(ModelViewSet):
    queryset = Doctor.objects.prefetch_related("specialties").order_by("last_name", "first_name")
    serializer_class = DoctorSerializer


class PatientViewSet(ModelViewSet):
    queryset = Patient.objects.order_by("last_name", "first_name")
    serializer_class = PatientSerializer


class SpecialtyViewSet(ModelViewSet):
    queryset = Specialty.objects.order_by("name")
    serializer_class = SpecialtySerializer


class AppointmentViewSet(ModelViewSet):
    queryset = Appointment.objects.select_related("doctor", "patient")
    serializer_class = AppointmentSerializer
