from django.apps import AppConfig as DjangoAppConfig
from django.utils.translation import gettext_lazy as _


class AppConfig(DjangoAppConfig):
    """Configuration entry point for the uuslug app."""

    default_auto_field = 'django.db.models.BigAutoField'
    label = name = 'uuslug'
    verbose_name = _('uuslug app')
