"""
Django models for the image gallery app.
"""
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class UserImage(models.Model):
    """
    Model to store user-uploaded images with captions and metadata.
    Each image is linked to a User through a ForeignKey relationship.
    """
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='uploaded_images',
        help_text="The user who uploaded this image"
    )
    image = models.ImageField(
        upload_to='images/',
        help_text="Upload an image file"
    )
    caption = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text="Optional caption for the image"
    )
    uploaded_at = models.DateTimeField(
        default=timezone.now,
        help_text="Timestamp when the image was uploaded"
    )
    is_edited = models.BooleanField(
        default=False,
        help_text="True if this image was created through gesture editing"
    )
    
    class Meta:
        ordering = ['-uploaded_at']  # Most recent images first
        verbose_name = "User Image"
        verbose_name_plural = "User Images"
        indexes = [
            models.Index(fields=['-uploaded_at']),
            models.Index(fields=['user', '-uploaded_at']),
        ]
    
    def __str__(self):
        """String representation of the UserImage."""
        return f"{self.user.username} - {self.image.name} ({self.uploaded_at.strftime('%Y-%m-%d %H:%M')})"
    
    def get_thumbnail_url(self):
        """
        Returns the URL for the image.
        In production, you might want to generate actual thumbnails using Pillow.
        """
        return self.image.url if self.image else None
    
    def get_display_caption(self):
        """Returns the caption or a default message."""
        return self.caption if self.caption else "No caption provided"
