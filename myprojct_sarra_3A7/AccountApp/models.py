from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, MaxLengthValidator
from django.core.validators import RegexValidator
from django.utils import timezone


number_validator = RegexValidator(r"^\d{8}$", "Le numéro doit contenir exactement 8 chiffres.")


def validate_birth_date(value):
    if value >= timezone.localdate():
        raise ValidationError("La date de naissance doit être antérieure à aujourd'hui.")


class User(AbstractUser):
    pass


class Specialty(models.Model):
    name = models.CharField(max_length=255)

    class Meta:
        verbose_name = "spécialité"
        verbose_name_plural = "spécialités"

    def __str__(self):
        return self.name


class Doctor(User):
    license_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6), MaxLengthValidator(6)],
    )
    phone = models.CharField(max_length=8, validators=[number_validator])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    specialties = models.ManyToManyField(
        "AccountApp.Specialty",
        related_name="doctors",
        blank=True,
    )

    class Meta:
        verbose_name = "médecin"
        verbose_name_plural = "médecins"

    def __str__(self):
        return f"Dr {self.first_name} {self.last_name}".strip()


class Patient(User):
    national_id = models.CharField(
        max_length=8,
        unique=True,
        validators=[RegexValidator(r"^\d{8}$", "L'identifiant doit contenir exactement 8 chiffres.")],
    )
    phone = models.CharField(max_length=8, validators=[number_validator])
    birth_date = models.DateField(validators=[validate_birth_date])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "patient"
        verbose_name_plural = "patients"

    def __str__(self):
        return f"{self.first_name} {self.last_name}".strip() or self.username


user = User
doctor = Doctor
patient = Patient
specialty = Specialty