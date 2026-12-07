from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DeleteView, ListView

from AppointmentApp.models import appointment
from .forms import DoctorForm
from .models import Doctor, Patient


def home(request, name):
    return HttpResponse(f"Welcome to the home page {name}!")


class DoctorListView(ListView):
    model = Doctor
    template_name = "accounts/liste.html"
    context_object_name = "doctors"
    queryset = Doctor.objects.prefetch_related("specialties")


class AddDoctorView(CreateView):
    model = Doctor
    form_class = DoctorForm
    template_name = "accounts/form.html"
    success_url = reverse_lazy("listedoctors")

    def form_valid(self, form):
        self.object = form.save(commit=False)
        self.object.set_unusable_password()
        self.object.save()
        form.save_m2m()
        return HttpResponseRedirect(self.get_success_url())


def detailDoctor(request, id):
    doctor_instance = get_object_or_404(Doctor, pk=id)
    appointments = doctor_instance.appointments.select_related("patient")
    return render(
        request,
        "accounts/detail_doctor.html",
        {"doc": doctor_instance, "liste": appointments},
    )


class PatientListView(ListView):
    model = Patient
    template_name = "accounts/patients.html"
    context_object_name = "patients"
    queryset = Patient.objects.order_by("last_name", "first_name")


def mes_rdv(request, patient_id):
    patient_instance = get_object_or_404(Patient, pk=patient_id)
    appointments = patient_instance.appointments.select_related("doctor")
    return render(
        request,
        "rendezvousbypatient.html",
        {"patient": patient_instance, "appointments": appointments},
    )


def detail_rdv(request, patient_id, rdv_id):
    patient_instance = get_object_or_404(Patient, pk=patient_id)
    appointment_instance = get_object_or_404(
        appointment.objects.select_related("doctor", "patient"),
        pk=rdv_id,
        patient=patient_instance,
    )
    return render(
        request,
        "accounts/appointment_detail.html",
        {"patient": patient_instance, "appointment": appointment_instance},
    )


@require_POST
def cancel_rdv(request, patient_id, pk):
    appointment_instance = get_object_or_404(
        appointment,
        pk=pk,
        patient_id=patient_id,
        status=appointment.Status.PENDING,
    )
    appointment_instance.status = appointment.Status.CANCELLED
    appointment_instance.save(update_fields=("status", "updated_at"))
    return redirect("mes_rdv", patient_id=patient_id)


class DeleteAppointmentView(DeleteView):
    model = appointment
    template_name = "accounts/confirm_delete_appointment.html"
    context_object_name = "appointment"

    def get_queryset(self):
        return appointment.objects.filter(patient_id=self.kwargs["patient_id"])

    def get_success_url(self):
        return reverse("mes_rdv", kwargs={"patient_id": self.kwargs["patient_id"]})