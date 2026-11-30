from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from .models import doctor


def home(request, name):
    return HttpResponse(f"Welcome to the home page {name}!")


class DoctorListView(ListView):
    model = doctor
    template_name = "accounts/liste.html"
    context_object_name = "doctors"


class AddDoctorView(CreateView):
    model = doctor
    template_name = "accounts/form.html"
    fields = (
        "username",
        "first_name",
        "last_name",
        "email",
        "license_number",
        "phone",
    )
    success_url = reverse_lazy("listedoctors")

    def form_valid(self, form):
        self.object = form.save(commit=False)
        self.object.set_unusable_password()
        self.object.save()
        form.save_m2m()
        return HttpResponseRedirect(self.get_success_url())


def detailDoctor(request, id):
    doctor_instance = get_object_or_404(doctor, pk=id)
    appointments = doctor_instance.appointments.all()
    return render(
        request,
        "accounts/detail_doctor.html",
        {"doc": doctor_instance, "liste": appointments},
    )
