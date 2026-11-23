from django.db import models
from AccountApp.models import doctor, patient
from django.core.exceptions import ValidationError
from django.utils import timezone
from django.core.validators import RegexValidator
# Create your models here.

class appointment(models.Model):
    reason=models.FileField()
    prescription=models.FileField(
        blank=True,
        upload_to='prescriptions/')
    class Status(models.TextChoices):
        PENDING = 'Pending', 'En attente'
        CONFIRMED = 'Confirmed', 'Confirmé'
        CANCELED = 'Canceled', 'Annulé'
    status=models.CharField(max_length=10,choices=Status.choices,default=Status.PENDING)
    duration_minutes=models.PositiveIntegerField(default=30)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    appointment_date=models.DateTimeField()
    doctor=models.ForeignKey(doctor,on_delete=models.CASCADE,related_name='appointments')
    patient=models.ForeignKey("AccountApp.patient",on_delete=models.CASCADE,related_name='appointments')
    def clean(self):
        modified_date = self._state.adding or (
            appointment.objects.filter(
                pk=self.pk,appointment_date=self.appointment_date
            ).exists() #pour retourner boolean
        )
        if modified_date and self.appointment_date < timezone.now():
            raise ValidationError("Appointment date cannot be in the past.")
        if self.appointment_date < timezone.now():
            raise ValidationError("Appointment date cannot be in the past.")
    class Meta:
        ordering=['-appointment_date']
        constraints=[
            models.UniqueConstraint(fields=['doctor','appointment_date'],
                                    name='unique_appointment_per_doctor',
                                    violation_error_message='This doctor already has an appointment at this date and time.'),
        ]
    def __str__(self):
        return f"le rendez-vous du patient {self.patient.username} avec le docteur {self.doctor.username} le {self.appointment_date.strftime('%Y-%m-%d %H:%M:%S')}"