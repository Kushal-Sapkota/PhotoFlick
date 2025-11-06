"""
URL configuration for the image gallery app.
"""
from django.urls import path
from . import views

urlpatterns = [
    # Upload image view
    path('upload/', views.upload_image, name='upload_image'),
    
    # Gallery view (user's own images)
    path('gallery/', views.gallery, name='gallery'),
    
    # Delete image view
    path('delete/<int:image_id>/', views.delete_image, name='delete_image'),
    
    # Edited images gallery
    path('edited/', views.edited_gallery, name='edited_gallery'),
    
    # Optional: Public gallery view (all users' images)
    path('all-gallery/', views.all_gallery, name='all_gallery'),
]
