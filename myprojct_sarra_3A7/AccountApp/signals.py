from django.contrib.auth.models import Group, Permission


def ensure_secretary_group(sender, **kwargs):
    group, _ = Group.objects.get_or_create(name="Secrétaires")
    permissions = Permission.objects.filter(
        content_type__app_label__in=("AccountApp", "AppointmentApp"),
        codename__in=(
            "add_appointment",
            "change_appointment",
            "view_appointment",
            "view_doctor",
            "view_patient",
            "view_specialty",
        ),
    )
    group.permissions.set(permissions)
