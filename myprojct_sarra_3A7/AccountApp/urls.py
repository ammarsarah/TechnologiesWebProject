from django.urls import path
from django.views.generic import RedirectView

from AppointmentApp.views import AppointmentUpdateView
from .views import (
    AddDoctorView,
    DeleteAppointmentView,
    DoctorListView,
    PatientListView,
    cancel_rdv,
    detailDoctor,
    detail_rdv,
    home,
    mes_rdv,
)

urlpatterns = [
    path(
        "",
        RedirectView.as_view(pattern_name="listedoctors", permanent=False),
        name="home",
    ),
    path("home/<str:name>/", home, name="homepage"),
    path("doctors/", DoctorListView.as_view(), name="listedoctors"),
    path("doctors/<int:id>/", detailDoctor, name="detaildoctor"),
    path("doctors/create/", AddDoctorView.as_view(), name="createdoctor"),
    path("patients/", PatientListView.as_view(), name="listpatients"),
    path("patients/<int:patient_id>/appointments/", mes_rdv, name="mes_rdv"),
    path(
        "patients/<int:patient_id>/appointments/<int:rdv_id>/",
        detail_rdv,
        name="detail_rdv",
    ),
    path(
        "patients/<int:patient_id>/appointments/<int:pk>/edit/",
        AppointmentUpdateView.as_view(),
        name="update_rdv",
    ),
    path(
        "patients/<int:patient_id>/appointments/<int:pk>/cancel/",
        cancel_rdv,
        name="cancel_rdv",
    ),
    path(
        "patients/<int:patient_id>/appointments/<int:pk>/delete/",
        DeleteAppointmentView.as_view(),
        name="delete_rdv",
    ),
]
