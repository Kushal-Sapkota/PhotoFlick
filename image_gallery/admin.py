"""
Admin configuration for the image gallery app.
"""
from django.contrib import admin
from .models import UserImage


@admin.register(UserImage)
class UserImageAdmin(admin.ModelAdmin):
    """
    Admin interface for managing user images.
    """
    list_display = ['id', 'user', 'caption_preview', 'uploaded_at', 'image_preview']
    list_filter = ['uploaded_at', 'user']
    search_fields = ['caption', 'user__username', 'user__email']
    date_hierarchy = 'uploaded_at'
    readonly_fields = ['uploaded_at', 'image_preview']
    
    fieldsets = (
        ('User Information', {
            'fields': ('user',)
        }),
        ('Image Details', {
            'fields': ('image', 'image_preview', 'caption')
        }),
        ('Metadata', {
            'fields': ('uploaded_at',)
        }),
    )
    
    def caption_preview(self, obj):
        """Display a truncated caption in the list view."""
        if obj.caption:
            return obj.caption[:50] + '...' if len(obj.caption) > 50 else obj.caption
        return '(No caption)'
    caption_preview.short_description = 'Caption'
    
    def image_preview(self, obj):
        """Display a thumbnail of the image in the admin."""
        if obj.image:
            return f'<img src="{obj.image.url}" style="max-height: 200px; max-width: 200px;" />'
        return '(No image)'
    image_preview.short_description = 'Preview'
    image_preview.allow_tags = True
