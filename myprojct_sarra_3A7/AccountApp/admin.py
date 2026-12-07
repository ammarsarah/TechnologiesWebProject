from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Doctor, Patient, Specialty, User
from AppointmentApp.admin import AppointmentInline


admin.site.site_header = "Administration médicale"
admin.site.site_title = "Administration médicale"
admin.site.index_title = "Gestion de la clinique"


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations", {"fields": ("email", "first_name", "last_name")}),
    )
    list_display = (
        "username",
        "first_name",
        "last_name",
        "email",
        "is_staff",
        "is_active",
    )
    list_filter = ("is_staff", "is_active", "groups")
    search_fields = ("username", "first_name", "last_name", "email")
    ordering = ("last_name", "first_name")


@admin.register(Doctor)
class DoctorAdminPersonalized(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "license_number", "phone")
    list_filter = ("specialties",)
    search_fields = ("license_number", "last_name", "first_name")
    ordering = ("last_name", "first_name")
    list_per_page = 20
    filter_horizontal = ("specialties",)
    fieldsets = (
        ("Compte", {"fields": ("username", "first_name", "last_name", "email", "is_active")}),
        ("Médecin", {"fields": ("license_number", "phone", "specialties")}),
    )

    def get_readonly_fields(self, request, obj=None):
        return ("license_number",) if obj else ()

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_unusable_password()
        super().save_model(request, obj, form, change)


@admin.register(Patient)
class PatientAdminPersonalized(admin.ModelAdmin):
    inlines = (AppointmentInline,)
    list_display = ("last_name", "first_name", "national_id", "phone", "birth_date")
    search_fields = ("last_name", "first_name", "national_id")
    ordering = ("last_name", "first_name")
    list_per_page = 20
    fieldsets = (
        ("Compte", {"fields": ("username", "first_name", "last_name", "email", "is_active")}),
        ("Patient", {"fields": ("national_id", "phone", "birth_date")}),
    )

    def get_readonly_fields(self, request, obj=None):
        return ("national_id",) if obj else ()

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_unusable_password()
        super().save_model(request, obj, form, change)


@admin.register(Specialty)
class SpecialtyAdminPersonalized(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
    ordering = ("name",)
    list_per_page = 20
