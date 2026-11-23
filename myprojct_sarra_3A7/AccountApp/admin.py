from django.contrib import admin
from .models import user, doctor, patient, specialty
from AppointmentApp.models import appointment

# Register your models here.
admin.site.register(user)

class AppointmentInline(admin.StackedInline):
    model = appointment
    extra = 1

class DoctorAdminPersonalized(admin.ModelAdmin):
    inlines = [AppointmentInline]

admin.site.register(specialty)
admin.site.register(doctor, DoctorAdminPersonalized)
admin.site.register(patient)
