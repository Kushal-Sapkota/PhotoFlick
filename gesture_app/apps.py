"""
Django app configuration for gesture recognition tools.
"""
from django.apps import AppConfig


class GestureAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'gesture_app'
    verbose_name = 'Gesture Recognition App'
