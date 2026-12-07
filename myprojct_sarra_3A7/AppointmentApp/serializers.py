from django.core.exceptions import ValidationError as DjangoValidationError
from django.utils import timezone
from rest_framework import serializers

from AccountApp.models import Doctor, Patient, Specialty
from .models import Appointment


def validate_model(instance):
    try:
        instance.full_clean()
    except DjangoValidationError as error:
        if hasattr(error, "message_dict"):
            details = error.message_dict
        else:
            details = {"non_field_errors": error.messages}
        raise serializers.ValidationError(details) from error


class DoctorSerializer(serializers.ModelSerializer):
    specialties = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Specialty.objects.all(),
        required=False,
    )

    class Meta:
        model = Doctor
        fields = (
            "id",
            "username",
            "first_name",
            "last_name",
            "email",
            "license_number",
            "phone",
            "specialties",
        )

    def get_fields(self):
        fields = super().get_fields()
        if self.instance:
            fields["license_number"].read_only = True
        return fields

    def create(self, validated_data):
        specialties = validated_data.pop("specialties", [])
        doctor = Doctor(**validated_data)
        doctor.set_unusable_password()
        validate_model(doctor)
        doctor.save()
        doctor.specialties.set(specialties)
        return doctor

    def update(self, instance, validated_data):
        specialties = validated_data.pop("specialties", None)
        for field, value in validated_data.items():
            setattr(instance, field, value)
        validate_model(instance)
        instance.save()
        if specialties is not None:
            instance.specialties.set(specialties)
        return instance


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = (
            "id",
            "username",
            "first_name",
            "last_name",
            "email",
            "national_id",
            "phone",
            "birth_date",
        )

    def get_fields(self):
        fields = super().get_fields()
        if self.instance:
            fields["national_id"].read_only = True
        return fields

    def create(self, validated_data):
        patient = Patient(**validated_data)
        patient.set_unusable_password()
        validate_model(patient)
        patient.save()
        return patient

    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        validate_model(instance)
        instance.save()
        return instance


class SpecialtySerializer(serializers.ModelSerializer):
    class Meta:
        model = Specialty
        fields = ("id", "name")


class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = (
            "id",
            "doctor",
            "patient",
            "appointment_date",
            "reason",
            "prescription",
            "duration_minutes",
            "status",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("created_at", "updated_at")

    def validate_appointment_date(self, value):
        date_changed = self.instance is None or value != self.instance.appointment_date
        if date_changed and value <= timezone.now():
            raise serializers.ValidationError(
                "La date du rendez-vous doit être dans le futur."
            )
        return value

    def create(self, validated_data):
        instance = Appointment(**validated_data)
        validate_model(instance)
        instance.save()
        return instance

    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        validate_model(instance)
        instance.save()
        return instance
