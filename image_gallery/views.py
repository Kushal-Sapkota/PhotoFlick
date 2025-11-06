"""
Django views for the image gallery app.
"""
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import UserImage
from .forms import ImageUploadForm, UserRegisterForm


@login_required
def upload_image(request):
    """
    View for uploading images.
    Requires user authentication.
    
    GET: Display the upload form
    POST: Process the uploaded image and save it to the database
    """
    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        
        if form.is_valid():
            # Create the image object but don't save to DB yet
            user_image = form.save(commit=False)
            # Associate the image with the logged-in user
            user_image.user = request.user
            # Now save to the database
            user_image.save()
            
            messages.success(
                request,
                'Your image has been uploaded successfully!'
            )
            return redirect('gallery')
        else:
            messages.error(
                request,
                'There was an error uploading your image. Please check the form and try again.'
            )
    else:
        form = ImageUploadForm()
    
    context = {
        'form': form,
        'page_title': 'Upload Image'
    }
    return render(request, 'image_gallery/upload.html', context)


@login_required
def gallery(request):
    """
    View for displaying user's uploaded images in a gallery.
    Requires user authentication.
    
    Shows images in a paginated grid with thumbnails, captions, and timestamps.
    Users only see their own uploaded images.
    """
    # Get all images uploaded by the current user
    user_images = UserImage.objects.filter(user=request.user)
    
    # Optional: Add search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        user_images = user_images.filter(
            Q(caption__icontains=search_query)
        )
    
    # Pagination: 12 images per page
    paginator = Paginator(user_images, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'page_title': 'My Gallery',
        'total_images': user_images.count(),
        'search_query': search_query
    }
    return render(request, 'image_gallery/gallery.html', context)


@login_required
def delete_image(request, image_id):
    """
    View for deleting an image.
    Requires user authentication.
    Only allows users to delete their own images.
    """
    try:
        user_image = UserImage.objects.get(id=image_id, user=request.user)
        
        # Delete the actual file from storage
        if user_image.image:
            user_image.image.delete()
        
        # Delete the database record
        user_image.delete()
        
        messages.success(request, 'Image deleted successfully!')
    except UserImage.DoesNotExist:
        messages.error(request, 'Image not found or you do not have permission to delete it.')
    
    return redirect('gallery')


@login_required
def edited_gallery(request):
    """
    View for displaying only gesture-edited images.
    Shows images that were saved from the realtime gesture editor.
    """
    # Get only edited images by the current user
    edited_images = UserImage.objects.filter(user=request.user, is_edited=True)
    
    # Optional: Add search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        edited_images = edited_images.filter(
            Q(caption__icontains=search_query)
        )
    
    # Pagination: 12 images per page
    paginator = Paginator(edited_images, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'page_title': 'Edited Images',
        'search_query': search_query,
        'is_public_gallery': False,
        'is_edited_gallery': True,
    }
    return render(request, 'image_gallery/gallery.html', context)


@login_required
def all_gallery(request):
    """
    Optional: View for displaying all users' images (public gallery).
    Requires user authentication.
    
    Shows all images from all users in a paginated grid.
    """
    # Get all images from all users
    all_images = UserImage.objects.select_related('user').all()
    
    # Optional: Add search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        all_images = all_images.filter(
            Q(caption__icontains=search_query) |
            Q(user__username__icontains=search_query)
        )
    
    # Pagination: 12 images per page
    paginator = Paginator(all_images, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'page_title': 'All Images',
        'total_images': all_images.count(),
        'search_query': search_query,
        'is_public_gallery': True
    }
    return render(request, 'image_gallery/gallery.html', context)


def register(request):
    """
    View for user registration.
    """
    if request.user.is_authenticated:
        return redirect('gallery')
    
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created successfully for {username}! Please log in.')
            return redirect('login')  # Redirect to login instead of auto-login
    else:
        form = UserRegisterForm()
    
    context = {
        'form': form,
        'page_title': 'Register'
    }
    return render(request, 'registration/register.html', context)


def logout_view(request):
    """
    Custom logout view that redirects to login.
    """
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('login')

