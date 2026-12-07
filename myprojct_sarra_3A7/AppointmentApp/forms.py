from django import forms

from .models import appointment


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = appointment
        fields = ("doctor", "appointment_date", "reason")
        labels = {
            "doctor": "Médecin",
            "appointment_date": "Date et heure du rendez-vous",
            "reason": "Motif",
        }
        widgets = {
            "appointment_date": forms.DateTimeInput(
                attrs={"type": "datetime-local"},
                format="%Y-%m-%dT%H:%M",
            ),
            "reason": forms.Textarea(attrs={"rows": 4}),
        }


class AppointmentUpdateForm(forms.ModelForm):
    class Meta:
        model = appointment
        fields = ("appointment_date", "reason")
        labels = {
            "appointment_date": "Date et heure du rendez-vous",
            "reason": "Motif",
        }
        widgets = {
            "appointment_date": forms.DateTimeInput(
                attrs={"type": "datetime-local"},
                format="%Y-%m-%dT%H:%M",
            ),
            "reason": forms.Textarea(attrs={"rows": 4}),
        }
