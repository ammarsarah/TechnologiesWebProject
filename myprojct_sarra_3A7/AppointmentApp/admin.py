from django.contrib import admin
from datetime import timedelta
from django.utils import timezone

from .models import Appointment


class DateRangeFilter(admin.SimpleListFilter):
    title = "Date du rendez-vous"
    parameter_name = "appointment_period"

    def lookups(self, request, model_admin):
        return (
            ("today", "Aujourd'hui"),
            ("upcoming", "À venir"),
            ("week", "Cette semaine"),
        )

    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == "today":
            return queryset.filter(appointment_date__date=today)
        if self.value() == "upcoming":
            return queryset.filter(appointment_date__date__gt=today)
        if self.value() == "week":
            start = today - timedelta(days=today.weekday())
            end = start + timedelta(days=7)
            return queryset.filter(
                appointment_date__date__gte=start,
                appointment_date__date__lt=end,
            )
        return queryset


class AppointmentInline(admin.StackedInline):
    model = Appointment
    extra = 0


@admin.action(description="Confirmer les rendez-vous sélectionnés")
def confirmed_appointments(modeladmin, request, queryset):
    queryset.update(status=Appointment.Status.CONFIRMED)


@admin.action(description="Annuler les rendez-vous sélectionnés")
def canceled_appointments(modeladmin, request, queryset):
    queryset.update(status=Appointment.Status.CANCELLED)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        "appointment_date",
        "doctor",
        "patient",
        "duration_minutes",
        "status",
    )
    list_filter = ("status", "doctor", DateRangeFilter)
    search_fields = (
        "patient__last_name",
        "patient__national_id",
        "doctor__last_name",
        "doctor__license_number",
    )
    actions = [confirmed_appointments, canceled_appointments]
    list_editable = ("status", "duration_minutes")
    list_per_page = 20
    date_hierarchy = "appointment_date"
    ordering = ("-appointment_date",)
    readonly_fields = ("created_at", "updated_at")
    fieldsets = (
        ("Participants", {"fields": ("doctor", "patient")}),
        ("Planification", {"fields": ("appointment_date", "duration_minutes", "status")}),
        ("Dossier", {"fields": ("reason", "prescription")}),
        ("Suivi", {"fields": ("created_at", "updated_at")}),
    )
