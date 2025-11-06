# Django Image Gallery - Quick Start Guide

## 🚀 Quick Setup (5 Minutes)

### Step 1: Install Dependencies
```bash
pip install Django>=4.0 Pillow>=10.0
```

### Step 2: Add to INSTALLED_APPS
In your `settings.py`:
```python
INSTALLED_APPS = [
    # ... other apps
    'image_gallery',
]
```

### Step 3: Configure Media Files
Add to the end of your `settings.py`:
```python
import os

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

### Step 4: Configure URLs
In your main `urls.py`:
```python
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # ... your existing URLs
    path('', include('image_gallery.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

### Step 5: Run Migrations
```bash
python manage.py makemigrations image_gallery
python manage.py migrate
```

### Step 6: Create Superuser (if needed)
```bash
python manage.py createsuperuser
```

### Step 7: Run Server
```bash
python manage.py runserver
```

### Step 8: Access the App
- Upload: http://127.0.0.1:8000/upload/
- Gallery: http://127.0.0.1:8000/gallery/

---

## 📋 Complete Settings Configuration

### settings.py

```python
"""
Complete Django settings for image gallery functionality
Add these configurations to your existing settings.py file
"""

import os
from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'your-secret-key-here'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = ['localhost', '127.0.0.1']

# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Your apps
    'image_gallery',  # Add this
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'your_project.urls'  # Replace with your project name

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
                'django.template.context_processors.media',  # Add this for media files
            ],
        },
    },
]

WSGI_APPLICATION = 'your_project.wsgi.application'  # Replace with your project name

# Database
# https://docs.djangoproject.com/en/4.0/ref/settings/#databases
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Password validation
# https://docs.djangoproject.com/en/4.0/ref/settings/#auth-password-validators
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# Internationalization
# https://docs.djangoproject.com/en/4.0/topics/i18n/
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'  # Change to your timezone, e.g., 'America/New_York'
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/4.0/howto/static-files/
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# Media files (User uploaded content)
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# File upload settings
FILE_UPLOAD_MAX_MEMORY_SIZE = 5242880  # 5MB in bytes
DATA_UPLOAD_MAX_MEMORY_SIZE = 5242880  # 5MB in bytes

# Default primary key field type
# https://docs.djangoproject.com/en/4.0/ref/settings/#default-auto-field
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Login/Logout settings
LOGIN_URL = '/accounts/login/'
LOGIN_REDIRECT_URL = '/gallery/'
LOGOUT_REDIRECT_URL = '/'

# Message framework settings
from django.contrib.messages import constants as messages
MESSAGE_TAGS = {
    messages.DEBUG: 'debug',
    messages.INFO: 'info',
    messages.SUCCESS: 'success',
    messages.WARNING: 'warning',
    messages.ERROR: 'danger',  # Bootstrap uses 'danger' instead of 'error'
}

# Production settings (uncomment when deploying)
# DEBUG = False
# ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
# SECURE_SSL_REDIRECT = True
# SESSION_COOKIE_SECURE = True
# CSRF_COOKIE_SECURE = True
```

---

## 📁 Main URLs Configuration

### your_project/urls.py

```python
"""
Main URL configuration for your Django project
Replace 'your_project' with your actual project name
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView

urlpatterns = [
    # Admin site
    path('admin/', admin.site.urls),
    
    # Authentication URLs (login, logout, password reset, etc.)
    path('accounts/', include('django.contrib.auth.urls')),
    
    # Image gallery app URLs
    path('', include('image_gallery.urls')),
    
    # Optional: Redirect root to gallery
    # path('', RedirectView.as_view(url='/gallery/', permanent=False)),
]

# Serve media files during development only
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
```

---

## 🔐 Authentication Templates (Optional)

If you want custom login/logout pages, create these templates:

### templates/registration/login.html

```html
{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Login - Image Gallery</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
    <div class="container">
        <div class="row justify-content-center mt-5">
            <div class="col-md-6">
                <div class="card">
                    <div class="card-header bg-primary text-white">
                        <h4 class="mb-0">Login</h4>
                    </div>
                    <div class="card-body">
                        <form method="post">
                            {% csrf_token %}
                            {{ form.as_p }}
                            <button type="submit" class="btn btn-primary">Login</button>
                        </form>
                    </div>
                </div>
            </div>
        </div>
    </div>
</body>
</html>
```

---

## 🧪 Testing Commands

```bash
# Run development server
python manage.py runserver

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files (for production)
python manage.py collectstatic

# Run tests
python manage.py test image_gallery
```

---

## 📦 requirements.txt

```
Django>=4.0,<5.0
Pillow>=10.0.0
```

---

## 🛠️ Common Commands

### Create a new Django project (if starting fresh)
```bash
django-admin startproject myproject
cd myproject
```

### Add the image_gallery app
```bash
# Copy the image_gallery folder to your project directory
# Then follow the setup steps above
```

### Run migrations
```bash
python manage.py makemigrations image_gallery
python manage.py migrate
```

### Create test users
```bash
python manage.py createsuperuser
```

### Start the server
```bash
python manage.py runserver
```

---

## 🎯 Testing Checklist

1. [ ] Dependencies installed
2. [ ] App added to INSTALLED_APPS
3. [ ] Media settings configured
4. [ ] URLs configured
5. [ ] Migrations created and applied
6. [ ] Superuser created
7. [ ] Server running
8. [ ] Can access upload page
9. [ ] Can upload an image
10. [ ] Can view gallery
11. [ ] Can delete images
12. [ ] Search works
13. [ ] Pagination works

---

## 🐛 Troubleshooting

### "No such table" error
```bash
python manage.py migrate
```

### Images not displaying
Check that MEDIA_URL and MEDIA_ROOT are configured, and media URL patterns are added.

### "No module named 'PIL'"
```bash
pip install Pillow
```

### Permission denied when uploading
Ensure the media directory is writable:
```bash
chmod -R 755 media/  # Linux/Mac
```

---

## 📞 Need Help?

- Check the full README.md for detailed documentation
- Review the code comments in each file
- Check Django documentation: https://docs.djangoproject.com/
- Check Pillow documentation: https://pillow.readthedocs.io/

---

## ✨ Features Included

- ✅ User authentication
- ✅ Image upload with preview
- ✅ Optional captions
- ✅ Gallery with thumbnails
- ✅ Search functionality
- ✅ Pagination
- ✅ Responsive design (Bootstrap 5)
- ✅ Delete images
- ✅ Admin interface
- ✅ File validation (size & type)
- ✅ Production-ready code
