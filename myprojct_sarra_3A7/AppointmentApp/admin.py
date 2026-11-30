from django.contrib import admin
from datetime import timedelta
from django.utils import timezone

from .models import appointment


class AppointmentDateFilter(admin.SimpleListFilter):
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


@admin.action(description="Mark selected appointments as confirmed")
def confirmed_appointments(modeladmin, request, queryset):
    queryset.update(status=appointment.Status.CONFIRMED)


@admin.register(appointment)
class AppointmentAdminPersonalized(admin.ModelAdmin):
    list_display = (
        "reason",
        "duration_minutes",
        "appointment_date",
        "status",
        "patient",
        "doctor",
    )
    list_filter = ("status", AppointmentDateFilter)
    search_fields = (
        "status",
        "reason",
        "patient__last_name",
        "doctor__last_name",
    )
    actions = [confirmed_appointments]
    list_editable = ("status", "duration_minutes")
    list_per_page = 2
    ordering = ("-appointment_date",)
    readonly_fields = ("created_at", "updated_at")
    fieldsets = (
        ("Description", {"fields": ("reason", "prescription", "status")}),
        ("Date et durée", {"fields": ("appointment_date", "duration_minutes")}),
        ("Docteur et patient", {"fields": ("doctor", "patient")}),
        ("Planification", {"fields": ("created_at", "updated_at")}),
    )
