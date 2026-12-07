from datetime import timedelta

from django.contrib.auth.models import Group
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from rest_framework.test import APIClient

from AccountApp.models import Doctor, Patient, User, doctor, patient
from .models import Appointment, appointment


class AppointmentStatusListTests(TestCase):
    def setUp(self):
        self.doctor = Doctor.objects.create(
            username="doctor",
            license_number="123456",
            phone="12345678",
        )
        self.patient = Patient.objects.create(
            username="patient",
            national_id="87654321",
            phone="87654321",
            birth_date=timezone.localdate() - timedelta(days=365 * 30),
        )
        self.pending = Appointment.objects.create(
            doctor=self.doctor,
            patient=self.patient,
            appointment_date=timezone.now() + timedelta(days=1),
            reason="Consultation en attente",
        )
        Appointment.objects.create(
            doctor=self.doctor,
            patient=self.patient,
            appointment_date=timezone.now() + timedelta(days=2),
            reason="Consultation confirmée",
            status=Appointment.Status.CONFIRMED,
        )

    def test_localized_status_route_filters_appointments(self):
        response = self.client.get(
            reverse("appointments:status", kwargs={"status": "en-attente"})
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.pending.reason)
        self.assertNotContains(response, "Consultation confirmée")

    def test_patient_appointments_use_the_named_template(self):
        response = self.client.get(
            reverse("mes_rdv", kwargs={"patient_id": self.patient.pk})
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "rendezvousbypatient.html")
        self.assertContains(response, self.pending.reason)

    def test_create_form_uses_default_duration_and_pending_status(self):
        response = self.client.post(
            reverse("appointments:create", kwargs={"patient_id": self.patient.pk}),
            {
                "doctor": self.doctor.pk,
                "appointment_date": (timezone.now() + timedelta(days=3))
                .replace(second=0, microsecond=0)
                .strftime("%Y-%m-%dT%H:%M"),
                "reason": "Nouvelle consultation",
            },
        )

        self.assertRedirects(
            response,
            reverse("mes_rdv", kwargs={"patient_id": self.patient.pk}),
        )
        created = Appointment.objects.get(reason="Nouvelle consultation")
        self.assertEqual(created.duration_minutes, 30)
        self.assertEqual(created.status, Appointment.Status.PENDING)

    def test_create_form_uses_username_when_patient_name_is_blank(self):
        unnamed_patient = Patient.objects.create(
            username="unnamed-patient",
            national_id="11223344",
            phone="11223344",
            birth_date=timezone.localdate() - timedelta(days=365 * 30),
        )

        response = self.client.get(
            reverse(
                "appointments:create",
                kwargs={"patient_id": unnamed_patient.pk},
            )
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Prendre un rendez-vous pour unnamed-patient")


class AppointmentModelTests(TestCase):
    def setUp(self):
        self.doctor = Doctor.objects.create(
            username="doctor",
            first_name="Ada",
            last_name="Lovelace",
            license_number="123456",
            phone="12345678",
        )
        self.patient = Patient.objects.create(
            username="patient",
            first_name="Grace",
            last_name="Hopper",
            national_id="87654321",
            phone="87654321",
            birth_date=timezone.localdate() - timedelta(days=365 * 30),
        )

    def test_past_appointment_date_is_rejected_when_created_or_changed(self):
        past_date = timezone.now() - timedelta(days=1)
        new_appointment = Appointment(
            doctor=self.doctor,
            patient=self.patient,
            appointment_date=past_date,
            reason="Consultation",
        )
        with self.assertRaises(ValidationError):
            new_appointment.full_clean()

        existing = Appointment.objects.create(
            doctor=self.doctor,
            patient=self.patient,
            appointment_date=timezone.now() + timedelta(days=1),
            reason="Consultation",
        )
        existing.appointment_date = past_date
        with self.assertRaises(ValidationError):
            existing.full_clean()

    def test_past_appointment_remains_editable_if_its_date_is_unchanged(self):
        existing = Appointment.objects.create(
            doctor=self.doctor,
            patient=self.patient,
            appointment_date=timezone.now() + timedelta(days=1),
            reason="Consultation",
        )
        past_date = timezone.now() - timedelta(days=1)
        Appointment.objects.filter(pk=existing.pk).update(appointment_date=past_date)
        existing.refresh_from_db()
        existing.reason = "Ordonnance ajoutée"

        existing.full_clean()
        existing.save()

        self.assertEqual(existing.reason, "Ordonnance ajoutée")


class AppointmentViewsTests(TestCase):
    def setUp(self):
        self.doctor = Doctor.objects.create(
            username="doctor",
            first_name="Ada",
            last_name="Lovelace",
            license_number="123456",
            phone="12345678",
        )
        self.patient = Patient.objects.create(
            username="patient",
            first_name="Grace",
            last_name="Hopper",
            national_id="87654321",
            phone="87654321",
            birth_date=timezone.localdate() - timedelta(days=365 * 30),
        )
        self.appointment = Appointment.objects.create(
            doctor=self.doctor,
            patient=self.patient,
            appointment_date=timezone.now() + timedelta(days=1),
            reason="Consultation",
        )

    def test_patient_and_appointment_pages_render(self):
        urls = (
            reverse("listpatients"),
            reverse("mes_rdv", kwargs={"patient_id": self.patient.pk}),
            reverse(
                "detail_rdv",
                kwargs={
                    "patient_id": self.patient.pk,
                    "rdv_id": self.appointment.pk,
                },
            ),
            reverse("appointments:list"),
            reverse(
                "appointments:status",
                kwargs={"status": "en-attente"},
            ),
            reverse(
                "appointments:detail",
                kwargs={"pk": self.appointment.pk},
            ),
        )
        for url in urls:
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 200)

    def test_appointment_forms_use_french_field_labels(self):
        create_response = self.client.get(
            reverse(
                "appointments:create",
                kwargs={"patient_id": self.patient.pk},
            )
        )
        update_response = self.client.get(
            reverse(
                "update_rdv",
                kwargs={
                    "patient_id": self.patient.pk,
                    "pk": self.appointment.pk,
                },
            )
        )

        self.assertContains(create_response, "Médecin")
        self.assertContains(create_response, "Date et heure du rendez-vous")
        self.assertContains(create_response, "Motif")
        self.assertContains(update_response, "Date et heure du rendez-vous")
        self.assertContains(update_response, "Motif")

    def test_patient_can_update_cancel_and_delete_pending_appointment(self):
        patient_id = self.patient.pk
        appointment_id = self.appointment.pk
        update_url = reverse(
            "update_rdv",
            kwargs={"patient_id": patient_id, "pk": appointment_id},
        )
        response = self.client.post(
            update_url,
            {
                "appointment_date": (timezone.now() + timedelta(days=3)).strftime(
                    "%Y-%m-%dT%H:%M"
                ),
                "reason": "Consultation de suivi",
            },
        )
        self.assertRedirects(response, reverse("mes_rdv", args=[patient_id]))
        self.appointment.refresh_from_db()
        self.assertEqual(self.appointment.reason, "Consultation de suivi")

        cancel_url = reverse(
            "cancel_rdv",
            kwargs={"patient_id": patient_id, "pk": appointment_id},
        )
        response = self.client.post(cancel_url)
        self.assertRedirects(response, reverse("mes_rdv", args=[patient_id]))
        self.appointment.refresh_from_db()
        self.assertEqual(self.appointment.status, Appointment.Status.CANCELLED)

        delete_url = reverse(
            "delete_rdv",
            kwargs={"patient_id": patient_id, "pk": appointment_id},
        )
        self.assertEqual(self.client.get(delete_url).status_code, 200)
        response = self.client.post(delete_url)
        self.assertRedirects(response, reverse("mes_rdv", args=[patient_id]))
        self.assertFalse(Appointment.objects.filter(pk=appointment_id).exists())

    def test_new_appointment_requires_a_future_date(self):
        create_url = reverse(
            "appointments:create",
            kwargs={"patient_id": self.patient.pk},
        )
        response = self.client.post(
            create_url,
            {
                "doctor": self.doctor.pk,
                "appointment_date": (timezone.now() - timedelta(days=1)).strftime(
                    "%Y-%m-%dT%H:%M"
                ),
                "reason": "Consultation",
                "duration_minutes": 30,
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Appointment.objects.count(), 1)


class AppointmentApiTests(TestCase):
    def setUp(self):
        self.doctor = Doctor.objects.create(
            username="doctor",
            first_name="Ada",
            last_name="Lovelace",
            license_number="123456",
            phone="12345678",
        )
        self.patient = Patient.objects.create(
            username="patient",
            first_name="Grace",
            last_name="Hopper",
            national_id="87654321",
            phone="87654321",
            birth_date=timezone.localdate() - timedelta(days=365 * 30),
        )
        self.client = APIClient()

    def test_api_requires_authentication(self):
        response = self.client.get("/api/doctors/")

        self.assertEqual(response.status_code, 403)

    def test_api_requires_model_permissions(self):
        self.client.force_authenticate(user=self.patient)
        response = self.client.get("/api/doctors/")

        self.assertEqual(response.status_code, 403)

    def test_secretaries_can_manage_but_not_delete_appointments(self):
        secretary = User.objects.create_user(
            username="secretary",
            is_staff=True,
        )
        secretary.groups.add(Group.objects.get(name="Secrétaires"))
        self.client.force_authenticate(user=secretary)
        payload = {
            "doctor": self.doctor.pk,
            "patient": self.patient.pk,
            "appointment_date": (timezone.now() + timedelta(days=2)).isoformat(),
            "reason": "Consultation",
            "duration_minutes": 30,
            "status": Appointment.Status.PENDING,
        }

        created = self.client.post("/api/appointments/", payload, format="json")
        self.assertEqual(created.status_code, 201, created.data)

        updated = self.client.patch(
            f"/api/appointments/{created.data['id']}/",
            {"status": Appointment.Status.CONFIRMED},
            format="json",
        )
        self.assertEqual(updated.status_code, 200, updated.data)

        deleted = self.client.delete(f"/api/appointments/{created.data['id']}/")
        self.assertEqual(deleted.status_code, 403)

    def test_authenticated_api_creates_appointment(self):
        self.client.force_authenticate(
            user=User.objects.create_superuser(
                username="admin",
                email="admin@example.com",
                password="test-password",
            )
        )
        response = self.client.post(
            "/api/appointments/",
            {
                "doctor": self.doctor.pk,
                "patient": self.patient.pk,
                "appointment_date": (timezone.now() + timedelta(days=2)).isoformat(),
                "reason": "Consultation",
                "duration_minutes": 30,
                "status": Appointment.Status.PENDING,
            },
            format="json",
        )

        self.assertEqual(response.status_code, 201, response.data)
        self.assertEqual(Appointment.objects.count(), 1)
