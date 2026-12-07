from django.urls import path, re_path

from .views import (
    AppointmentCreateView,
    AppointmentDetailView,
    AppointmentListView,
    AppointmentStatusListView,
)

app_name = "appointments"

urlpatterns = [
    path("", AppointmentListView.as_view(), name="list"),
    re_path(
        r"^rendez-vous/(?P<status>en-attente|confirme|annule)/$",
        AppointmentStatusListView.as_view(),
        name="status",
    ),
    path("<int:pk>/", AppointmentDetailView.as_view(), name="detail"),
    path(
        "patient/<int:patient_id>/create/",
        AppointmentCreateView.as_view(),
        name="create",
    ),
]
