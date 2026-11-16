from django.db import models
from AccountApp.models import doctor, patient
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
    duration_minutes=models.positiveIntegerField(default=30)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    appointment_date=models.DateTimeField()
    doctor=models.ForeignKey(doctor,on_delete=models.CASCADE,related_name='appointments')
    patient=models.ForeignKey("AccountApp.patient",on_delete=models.CASCADE,related_name='appointments')
    class Meta:
        ordering=['-appointment_date']
        constraints=[
            models.UniqueConstraint(fields=['doctor','appointment_date'],name='unique_appointment_per_doctor',violation_error_message='This doctor already has an appointment at this date and time.'),
        ]