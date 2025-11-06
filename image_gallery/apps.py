"""
Image gallery Django app configuration.
"""
from django.apps import AppConfig


class ImageGalleryConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'image_gallery'
    verbose_name = 'Image Gallery'
