# Django Image Gallery - Setup and Installation Guide

## Overview
This is a complete Django image upload system with user authentication, allowing users to upload, view, and manage their images in a gallery.

## Features
✅ User authentication required for all actions
✅ Image upload with optional captions
✅ Images linked to uploading user
✅ Automatic storage in `media/images/` folder
✅ Gallery view with thumbnails and metadata
✅ Image search functionality
✅ Pagination (12 images per page)
✅ Responsive Bootstrap 5 UI
✅ Image preview before upload
✅ Delete functionality for own images
✅ Admin interface for image management

---

## Installation Steps

### 1. Prerequisites
- Python 3.8 or higher
- Django 4.0 or higher
- Pillow (for image handling)

### 2. Install Required Packages

```bash
pip install Django>=4.0
pip install Pillow>=10.0
```

Or create a `requirements.txt` file:
```
Django>=4.0
Pillow>=10.0
```

Then install:
```bash
pip install -r requirements.txt
```

### 3. Configure Django Settings

Add the following to your Django project's `settings.py`:

#### A. Add the app to INSTALLED_APPS
```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Your apps
    'image_gallery',  # Add this line
]
```

#### B. Configure Media Files
Add these settings at the end of `settings.py`:

```python
import os

# Media files (User uploaded content)
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

#### C. Configure Login Settings (Optional)
```python
# Login settings
LOGIN_URL = '/accounts/login/'
LOGIN_REDIRECT_URL = '/gallery/'
LOGOUT_REDIRECT_URL = '/'
```

### 4. Configure Project URLs

Edit your main project's `urls.py` (e.g., `myproject/urls.py`):

```python
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Authentication URLs (if not already configured)
    path('accounts/', include('django.contrib.auth.urls')),
    
    # Image gallery URLs
    path('', include('image_gallery.urls')),
]

# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

### 5. Run Migrations

```bash
# Create migrations for the image_gallery app
python manage.py makemigrations image_gallery

# Apply migrations
python manage.py migrate
```

### 6. Create a Superuser (if not already done)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### 7. Create Media Directories

The media directory will be created automatically when the first image is uploaded, but you can create it manually:

**For Linux/Mac:**
```bash
mkdir -p media/images
```

**For Windows (PowerShell):**
```powershell
New-Item -ItemType Directory -Force -Path media\images
```

---

## Testing the Application

### 1. Start the Development Server

```bash
python manage.py runserver
```

### 2. Access the Application

- **Upload Page**: http://127.0.0.1:8000/upload/
- **Gallery Page**: http://127.0.0.1:8000/gallery/
- **Admin Interface**: http://127.0.0.1:8000/admin/

### 3. Test the Upload Feature

1. Navigate to http://127.0.0.1:8000/upload/
2. Select an image file (JPG, PNG, GIF, or WebP)
3. Optionally add a caption
4. Preview the image
5. Click "Upload Image"
6. You should be redirected to the gallery

### 4. Test the Gallery

1. Navigate to http://127.0.0.1:8000/gallery/
2. View your uploaded images as thumbnails
3. Click on an image to view it in full size (modal)
4. Try the search functionality
5. Test pagination if you have more than 12 images

### 5. Test Delete Functionality

1. Hover over an image in the gallery
2. Click the delete button (trash icon)
3. Confirm deletion
4. The image should be removed from both the database and storage

---

## File Structure

```
image_gallery/
├── __init__.py
├── admin.py              # Admin interface configuration
├── apps.py               # App configuration
├── forms.py              # Image upload form
├── models.py             # UserImage model
├── urls.py               # URL patterns
├── views.py              # Upload and gallery views
├── migrations/           # Database migrations
│   └── __init__.py
└── templates/
    └── image_gallery/
        ├── upload.html   # Upload page template
        └── gallery.html  # Gallery page template
```

---

## Production Deployment

### 1. Media File Storage

For production, you should use a proper file storage service:

#### Option A: Amazon S3
```bash
pip install django-storages boto3
```

In `settings.py`:
```python
# AWS S3 Settings
AWS_ACCESS_KEY_ID = 'your-access-key'
AWS_SECRET_ACCESS_KEY = 'your-secret-key'
AWS_STORAGE_BUCKET_NAME = 'your-bucket-name'
AWS_S3_REGION_NAME = 'us-east-1'

DEFAULT_FILE_STORAGE = 'storages.backends.s3boto3.S3Boto3Storage'
```

#### Option B: Cloud Storage (Google Cloud, Azure, etc.)
Use appropriate django-storages backends for your cloud provider.

### 2. Security Settings

In production `settings.py`:
```python
# Security settings
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']

# HTTPS settings
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# File upload security
FILE_UPLOAD_MAX_MEMORY_SIZE = 5242880  # 5MB
DATA_UPLOAD_MAX_MEMORY_SIZE = 5242880  # 5MB
```

### 3. Serve Static and Media Files

Use a web server like Nginx to serve media files:

**Nginx configuration example:**
```nginx
location /media/ {
    alias /path/to/your/project/media/;
    expires 30d;
}
```

### 4. Database Optimization

Add database indexes (already included in the model):
- Index on `uploaded_at` for sorting
- Composite index on `user` and `uploaded_at` for user-specific queries

---

## Advanced Features (Optional)

### 1. Generate Actual Thumbnails

Install Pillow and create thumbnails:

```python
# In models.py
from PIL import Image
from django.core.files.base import ContentFile
from io import BytesIO

def save(self, *args, **kwargs):
    # Generate thumbnail here
    super().save(*args, **kwargs)
```

### 2. Add Image Compression

Automatically compress uploaded images:

```bash
pip install pillow
```

Add compression logic in the form's `clean_image` method or model's `save` method.

### 3. Add Tags/Categories

Extend the model:
```python
tags = models.CharField(max_length=200, blank=True)
category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
```

### 4. Add Social Features

- Like/favorite images
- Comments on images
- Share functionality
- Public vs private images

---

## Troubleshooting

### Issue: Images not displaying
**Solution:** Ensure media URL configuration is correct and development server is serving media files.

### Issue: "No module named 'PIL'"
**Solution:** Install Pillow: `pip install Pillow`

### Issue: Upload fails with "Request Entity Too Large"
**Solution:** Increase file upload size limits in Django settings.

### Issue: Images deleted from folder but not database
**Solution:** Use the delete view provided, which handles both file and database deletion.

### Issue: Permission denied when uploading
**Solution:** Ensure the `media/` directory has proper write permissions.

---

## API Endpoints

| URL | View | Method | Authentication | Description |
|-----|------|--------|----------------|-------------|
| `/upload/` | `upload_image` | GET, POST | Required | Upload image form and processing |
| `/gallery/` | `gallery` | GET | Required | View user's uploaded images |
| `/delete/<id>/` | `delete_image` | POST | Required | Delete an image |
| `/all-gallery/` | `all_gallery` | GET | Required | View all users' images (optional) |

---

## Model Schema

### UserImage Model

| Field | Type | Description |
|-------|------|-------------|
| `id` | AutoField | Primary key |
| `user` | ForeignKey(User) | User who uploaded the image |
| `image` | ImageField | The uploaded image file |
| `caption` | CharField | Optional image caption (max 255 chars) |
| `uploaded_at` | DateTimeField | Timestamp of upload |

**Relationships:**
- `user` → Django's built-in User model (CASCADE delete)

**Indexes:**
- `uploaded_at` (descending)
- Composite: `user` + `uploaded_at` (descending)

---

## Testing Checklist

- [ ] User can register/login
- [ ] Logged-in user can access upload page
- [ ] User can upload an image with caption
- [ ] User can upload an image without caption
- [ ] Image preview works before upload
- [ ] Uploaded images appear in gallery
- [ ] Gallery shows correct metadata (caption, date, time)
- [ ] Images are sorted by most recent first
- [ ] Pagination works correctly
- [ ] Search functionality works
- [ ] User can delete their own images
- [ ] Deleted images are removed from storage
- [ ] Users cannot access upload/gallery when logged out
- [ ] File size validation works (max 5MB)
- [ ] File type validation works
- [ ] Admin can manage images in Django admin

---

## Support and Customization

### Customizing the Upload Form
Edit `image_gallery/forms.py` to modify validation rules, file size limits, or add new fields.

### Customizing Templates
Edit templates in `image_gallery/templates/image_gallery/` to change the UI, styling, or layout.

### Customizing Models
Edit `image_gallery/models.py` to add new fields or relationships. Remember to run `makemigrations` and `migrate` after changes.

---

## License
This code is provided as-is for educational and commercial use.

## Credits
- Bootstrap 5 for UI components
- Bootstrap Icons for icon set
- Django framework
- Pillow for image processing
