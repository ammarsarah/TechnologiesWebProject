from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, MaxLengthValidator
from django.core.validators import RegexValidator
from django.utils import timezone
# Create your models here.
class specialty(models.Model):
    name=models.CharField(max_length=255)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    doctors=models.ManyToManyField('AccountApp.doctor',related_name='specialties')
    class Meta:
        verbose_name= "specialty"
        verbose_name_plural= "specialties"

class user(AbstractUser):
    pass

class doctor(user):
    license_number = models.CharField(max_length=6,unique=True,validators=[MinLengthValidator(6),MaxLengthValidator(6)])
    phone=models.CharField(max_length=8)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    specialities=models.ManyToManyField('AccountApp.specialty',related_name='specialists')
    class Meta:
        verbose_name= "doctor"
        verbose_name_plural= "doctors"

number_validator = RegexValidator(r'^\d{8}$', 'Phone number must be exactly 8 digits.')

def validate_birth_date(v):
    if v>= timezone.localdate():
        raise ValidationError("la date de naissance doit etre inferieure a la date d'aujourd'hui.")

class patient(user):
    national_id = models.CharField(max_length=8,unique=True,validators=[RegexValidator(r'^\d{8}$', 'National ID must be exactly 8 digits.')])
    phone=models.CharField(max_length=8,validators=[number_validator])
    birth_date=models.DateField(validators=[validate_birth_date])
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    class Meta:
        verbose_name= "patient"
        verbose_name_plural= "patients"