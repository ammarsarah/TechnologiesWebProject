from rest_framework.routers import DefaultRouter

from .api_views import (
    AppointmentViewSet,
    DoctorViewSet,
    PatientViewSet,
    SpecialtyViewSet,
)

router = DefaultRouter()
router.register("doctors", DoctorViewSet)
router.register("patients", PatientViewSet)
router.register("specialties", SpecialtyViewSet)
router.register("appointments", AppointmentViewSet)

urlpatterns = router.urls
