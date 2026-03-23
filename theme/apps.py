from django.apps import AppConfig
from tailwind.apps import AppConfig as TailwindAppConfig


class ThemeConfig(TailwindAppConfig):
    name = 'theme'
