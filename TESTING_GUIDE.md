# Django Image Gallery - Testing Guide

## Problem: "Can't test - no file or directory"

This means you need to set up a Django project first. The `image_gallery` app needs to be part of a Django project.

## Quick Setup to Test (5 Minutes)

### Option 1: Create a New Django Project (Recommended)

```powershell
# Navigate to your project directory
cd "d:\BIT th Sem\BIT 7th Sem\New Project\Django-1"

# Install Django and Pillow if not already installed
pip install Django>=4.0 Pillow>=10.0

# Create a new Django project
django-admin startproject myproject .

# The image_gallery app is already there, so just configure it
```

Now your structure will look like:
```
Django-1/
├── myproject/          # Django project (NEW)
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── image_gallery/      # Your image gallery app (ALREADY EXISTS)
├── manage.py           # Django management script (NEW)
└── db.sqlite3          # Database (will be created)
```

### Step-by-Step Setup

#### 1. Create Django Project
```powershell
cd "d:\BIT th Sem\BIT 7th Sem\New Project\Django-1"
django-admin startproject myproject .
```

#### 2. Configure settings.py
Edit `myproject/settings.py` and add these lines:

```python
# Find INSTALLED_APPS and add 'image_gallery'
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'image_gallery',  # ADD THIS
]

# Find TEMPLATES and add media context processor
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'django.template.context_processors.media',  # ADD THIS
            ],
        },
    },
]

# Add at the END of the file:
import os

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

LOGIN_URL = '/accounts/login/'
LOGIN_REDIRECT_URL = '/gallery/'
LOGOUT_REDIRECT_URL = '/'

FILE_UPLOAD_MAX_MEMORY_SIZE = 5242880  # 5MB
DATA_UPLOAD_MAX_MEMORY_SIZE = 5242880
```

#### 3. Configure URLs
Edit `myproject/urls.py`:

```python
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('', include('image_gallery.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

#### 4. Run Migrations
```powershell
python manage.py makemigrations image_gallery
python manage.py migrate
```

#### 5. Create Superuser
```powershell
python manage.py createsuperuser
```
Enter username, email, and password when prompted.

#### 6. Run Server
```powershell
python manage.py runserver
```

#### 7. Test the Application
Open your browser and go to:
- **Upload**: http://127.0.0.1:8000/upload/
- **Gallery**: http://127.0.0.1:8000/gallery/
- **Admin**: http://127.0.0.1:8000/admin/

---

### Option 2: Use Existing Django Project

If you already have a Django project:

```powershell
# Copy the image_gallery folder to your existing project
# Then follow steps 2-7 above
```

---

## Complete PowerShell Script to Test

Save this as `setup_and_test.ps1`:

```powershell
# Navigate to project directory
Set-Location "d:\BIT th Sem\BIT 7th Sem\New Project\Django-1"

# Install dependencies
Write-Host "Installing dependencies..." -ForegroundColor Green
pip install Django Pillow

# Create Django project if it doesn't exist
if (-not (Test-Path "manage.py")) {
    Write-Host "Creating Django project..." -ForegroundColor Green
    django-admin startproject myproject .
}

# Run migrations
Write-Host "Running migrations..." -ForegroundColor Green
python manage.py makemigrations image_gallery
python manage.py migrate

# Create superuser (skip if already exists)
Write-Host "Create a superuser account:" -ForegroundColor Yellow
python manage.py createsuperuser

# Run server
Write-Host "Starting development server..." -ForegroundColor Green
Write-Host "Visit http://127.0.0.1:8000/upload/ to test" -ForegroundColor Cyan
python manage.py runserver
```

Run it:
```powershell
.\setup_and_test.ps1
```

---

## Manual Testing Commands

```powershell
# 1. Install dependencies
pip install Django Pillow

# 2. Create project (if needed)
django-admin startproject myproject .

# 3. Make migrations
python manage.py makemigrations image_gallery

# 4. Apply migrations
python manage.py migrate

# 5. Create superuser
python manage.py createsuperuser

# 6. Run server
python manage.py runserver
```

---

## Verify File Structure

Your final structure should look like:

```
Django-1/
├── myproject/              # Django project configuration
│   ├── __init__.py
│   ├── settings.py         # Configure this
│   ├── urls.py             # Configure this
│   ├── wsgi.py
│   └── asgi.py
├── image_gallery/          # Image gallery app (provided)
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   ├── admin.py
│   ├── templates/
│   │   └── image_gallery/
│   │       ├── upload.html
│   │       └── gallery.html
│   └── migrations/
├── media/                  # Auto-created when first image uploaded
│   └── images/
├── manage.py               # Django management script
└── db.sqlite3              # Database (auto-created)
```

---

## Troubleshooting

### "django-admin: command not found"
```powershell
pip install Django
```

### "No module named 'PIL'"
```powershell
pip install Pillow
```

### "Can't find manage.py"
You need to create a Django project first:
```powershell
django-admin startproject myproject .
```

### Port already in use
```powershell
python manage.py runserver 8001
```

---

## Quick Test Checklist

- [ ] Django and Pillow installed
- [ ] Django project created (myproject)
- [ ] settings.py configured
- [ ] urls.py configured
- [ ] Migrations run
- [ ] Superuser created
- [ ] Server running
- [ ] Can access http://127.0.0.1:8000/upload/
- [ ] Can upload an image
- [ ] Can view gallery

---

## Need Help?

If you're still having issues, please provide:
1. The exact error message
2. Output of: `python --version`
3. Output of: `pip list | findstr Django`
4. Your current directory structure
