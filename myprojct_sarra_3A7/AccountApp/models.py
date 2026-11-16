from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, MaxLengthValidator
# Create your models here.
class specialty(models.Model):
    name=models.CharField(max_length=255)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    doctors=models.ManyToManyField('AccountApp.doctor',related_name='specialties')
class usser(abstractUser):
    pass

class doctor(user):
    license_number = models.CharField(max_length=6,unique=True,validators=[MinLengthValidator(6),MaxLengthValidator(6)])
    phone=models.CharField(max_length=8)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    specialities=models.ManyToManyField('AccountApp.specialty',related_name='doctors')
numberValidator = RegexValidator(r'^\d{8}$', 'Phone number must be exactly 8 digits.')
def validate_birth_date(v):
    if v>= timezone.localdate():
        raise ValidationError('la date de naisssance doit etre inferieur a la date d'aujourdhui.')
class patient(user):
    national_id = models.CharField(max_length=8,unique=True,validators=[RegexValidator(r'^\d{8}$', 'National ID must be exactly 8 digits.')])
    phone=models.CharField(max_length=8,validators=[numberValidator()])
    birth_date=models.DateField(validators=[validate_birth_date])
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)


s.doctors
s.set_doctors