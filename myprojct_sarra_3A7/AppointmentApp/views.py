from django.http import Http404
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse
from django.views.generic import CreateView, DetailView, ListView, UpdateView

from AccountApp.models import Patient
from .forms import AppointmentForm, AppointmentUpdateForm
from .models import appointment


class AppointmentListView(ListView):
    model = appointment
    template_name = "appointments/list.html"
    context_object_name = "appointments"
    queryset = appointment.objects.select_related("doctor", "patient")


class AppointmentStatusListView(AppointmentListView):
    def get_queryset(self):
        status = {
            "en-attente": appointment.Status.PENDING,
            "confirme": appointment.Status.CONFIRMED,
            "annule": appointment.Status.CANCELLED,
        }.get(self.kwargs["status"])
        if status is None:
            raise Http404("Statut de rendez-vous inconnu.")
        return super().get_queryset().filter(status=status)


class AppointmentDetailView(DetailView):
    model = appointment
    template_name = "appointments/detail.html"
    context_object_name = "appointment"
    queryset = appointment.objects.select_related("doctor", "patient")


class AppointmentCreateView(CreateView):
    model = appointment
    form_class = AppointmentForm
    template_name = "appointments/form.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["patient"] = get_object_or_404(
            Patient,
            pk=self.kwargs["patient_id"],
        )
        return context

    def form_valid(self, form):
        form.instance.patient = get_object_or_404(
            Patient,
            pk=self.kwargs["patient_id"],
        )
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("mes_rdv", kwargs={"patient_id": self.kwargs["patient_id"]})

class AppointmentUpdateView(UpdateView):
    model = appointment
    form_class = AppointmentUpdateForm
    template_name = "accounts/update_appointment.html"
    context_object_name = "appointment"

    def get_queryset(self):
        return appointment.objects.filter(
            patient_id=self.kwargs["patient_id"],
            status=appointment.Status.PENDING,
        )

    def get_success_url(self):
        return reverse("mes_rdv", kwargs={"patient_id": self.kwargs["patient_id"]})
