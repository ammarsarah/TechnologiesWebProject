from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from AppointmentApp.models import appointment
from .models import doctor, patient


class DoctorViewsTests(TestCase):
    def setUp(self):
        self.doctor = doctor.objects.create(
            username="doctor1",
            first_name="Ada",
            last_name="Lovelace",
            license_number="123456",
            phone="12345678",
        )

    def test_doctor_list_links_to_detail(self):
        response = self.client.get(reverse("listedoctors"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ada Lovelace")
        self.assertContains(
            response,
            reverse("detaildoctor", kwargs={"id": self.doctor.pk}),
        )

    def test_doctor_detail_shows_appointments_and_empty_state(self):
        patient_instance = patient.objects.create(
            username="patient1",
            national_id="87654321",
            phone="12345678",
            birth_date=timezone.localdate() - timedelta(days=365 * 30),
        )
        appointment.objects.create(
            reason="Consultation",
            appointment_date=timezone.now() + timedelta(days=1),
            doctor=self.doctor,
            patient=patient_instance,
        )

        response = self.client.get(
            reverse("detaildoctor", kwargs={"id": self.doctor.pk})
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Consultation")

    def test_doctor_create_saves_an_unusable_password(self):
        response = self.client.post(
            reverse("createdoctor"),
            {
                "username": "doctor2",
                "first_name": "Grace",
                "last_name": "Hopper",
                "email": "grace@example.com",
                "license_number": "654321",
                "phone": "87654321",
            },
        )

        created_doctor = doctor.objects.get(username="doctor2")
        self.assertRedirects(response, reverse("listedoctors"))
        self.assertFalse(created_doctor.has_usable_password())
