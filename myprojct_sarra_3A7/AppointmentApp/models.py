from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.utils import timezone


class Appointment(models.Model):
    reason = models.TextField()
    prescription = models.FileField(
        blank=True,
        upload_to="prescriptions/",
        validators=[FileExtensionValidator(allowed_extensions=["pdf"])],
    )

    class Status(models.TextChoices):
        PENDING = "pending", "En attente"
        CONFIRMED = "confirmed", "Confirmé"
        CANCELLED = "cancelled", "Annulé"

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
    )
    duration_minutes = models.PositiveIntegerField(default=30)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    appointment_date = models.DateTimeField()
    doctor = models.ForeignKey(
        "AccountApp.Doctor",
        on_delete=models.CASCADE,
        related_name="appointments",
    )
    patient = models.ForeignKey(
        "AccountApp.Patient",
        on_delete=models.CASCADE,
        related_name="appointments",
    )

    def clean(self):
        super().clean()
        if not self.appointment_date:
            return

        date_changed = self._state.adding
        if not self._state.adding:
            previous_date = (
                type(self).objects.filter(pk=self.pk)
                .values_list("appointment_date", flat=True)
                .first()
            )
            date_changed = previous_date != self.appointment_date

        if date_changed and self.appointment_date <= timezone.now():
            raise ValidationError(
                {"appointment_date": "La date du rendez-vous doit être dans le futur."}
            )

    class Meta:
        ordering = ["-appointment_date"]
        constraints = [
            models.UniqueConstraint(
                fields=["doctor", "appointment_date"],
                name="unique_appointment_per_doctor",
                violation_error_message="Ce médecin a déjà un rendez-vous à cette date et heure.",
            ),
        ]

    def __str__(self):
        return (
            f"Rendez-vous de {self.patient} avec {self.doctor} "
            f"le {self.appointment_date:%d/%m/%Y à %H:%M}"
        )


appointment = Appointment