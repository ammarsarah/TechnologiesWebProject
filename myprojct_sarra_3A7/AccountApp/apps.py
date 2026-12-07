from django.apps import AppConfig
from django.db.models.signals import post_migrate


class AccountappConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'AccountApp'

    def ready(self):
        from .signals import ensure_secretary_group

        post_migrate.connect(
            ensure_secretary_group,
            sender=self,
            dispatch_uid="AccountApp.ensure_secretary_group",
        )
