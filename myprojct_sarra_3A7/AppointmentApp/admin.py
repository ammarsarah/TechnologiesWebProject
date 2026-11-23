from django.contrib import admin
from .models import appointment
from AccountApp.models import doctor, patient

# Register your models here.
@admin.action(description="Mark selected appointments as confirmed")
def confirmed_appointments(modeladmin, request, queryset):
    queryset.update(status='Confirmed')
class DoctorPerso(admin.StackedInline):
    model = doctor

#admin.site.register(appointment)
@admin.register(appointment)
class AppointmentAdminPersonalized(admin.ModelAdmin):
    list_display = ('reason', 'status','duration_minutes', 'appointment_date',)
    list_filter = ('status', 'doctor', 'patient')
    search_fields = ('doctor__username', 'patient__username', 'appointment_date')
    list_editable = ('status', 'duration_minutes',)
    list_per_page = 2
    ordering = ('-appointment_date',)
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Description', {
            'fields': ('reason', 'prescription', 'status')
        }),
        ('Date + Duration', {
            'fields': ('appointment_date', 'duration_minutes')
        }),
        ('Doctor + Patient', {
            'fields': ('doctor', 'patient')
        }),
        ('planification', {
            'fields': ('created_at', 'updated_at')
        }),
    )
