from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import user, doctor, patient, specialty
from AppointmentApp.models import appointment


@admin.register(user)
class UserAdminPersonalized(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations", {"fields": ("email", "first_name", "last_name")}),
    )


class AppointmentInline(admin.TabularInline):
    model = appointment
    extra = 1


class DoctorAdminPersonalized(admin.ModelAdmin):
    inlines = [AppointmentInline]
    list_display = ("last_name", "first_name", "phone", "license_number")
    search_fields = ("last_name", "first_name", "license_number")
    ordering = ("last_name",)


@admin.register(patient)
class PatientAdminPersonalized(admin.ModelAdmin):
    list_display = ("last_name", "first_name", "phone", "national_id")
    search_fields = ("last_name", "first_name", "national_id")
    ordering = ("last_name",)


@admin.register(specialty)
class SpecialtyAdminPersonalized(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
    ordering = ("name",)


admin.site.register(doctor, DoctorAdminPersonalized)
