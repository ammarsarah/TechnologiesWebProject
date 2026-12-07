from django import forms

from .models import Doctor


class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = (
            "username",
            "first_name",
            "last_name",
            "email",
            "license_number",
            "phone",
            "specialties",
        )
        labels = {
            "username": "Nom d'utilisateur",
            "first_name": "Prénom",
            "last_name": "Nom",
            "email": "Adresse électronique",
            "license_number": "Numéro de licence",
            "phone": "Téléphone",
            "specialties": "Spécialités",
        }
