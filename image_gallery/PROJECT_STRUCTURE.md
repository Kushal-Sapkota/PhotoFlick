# Example Django Project Structure with Image Gallery

This document shows how the image_gallery app fits into a complete Django project.

## Complete Project Structure

```
myproject/                          # Main project directory
│
├── myproject/                      # Project configuration package
│   ├── __init__.py
│   ├── settings.py                 # Main settings file (CONFIGURE THIS)
│   ├── urls.py                     # Main URL configuration (CONFIGURE THIS)
│   ├── wsgi.py
│   └── asgi.py
│
├── image_gallery/                  # Image gallery app (THIS IS PROVIDED)
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   ├── tests.py
│   ├── requirements.txt
│   ├── README.md
│   ├── QUICKSTART.md
│   ├── IMPLEMENTATION_GUIDE.md
│   ├── settings_example.py
│   ├── migrations/
│   │   └── __init__.py
│   └── templates/
│       └── image_gallery/
│           ├── upload.html
│           └── gallery.html
│
├── templates/                      # Optional: Project-level templates
│   └── registration/
│       ├── login.html              # Custom login page
│       └── logout.html             # Custom logout page
│
├── static/                         # Project-level static files
│   ├── css/
│   ├── js/
│   └── images/
│
├── media/                          # User-uploaded files (AUTO-CREATED)
│   └── images/                     # Uploaded images stored here
│
├── manage.py                       # Django management script
├── db.sqlite3                      # Database file (AUTO-CREATED)
└── requirements.txt                # Project requirements
```

## Step-by-Step Integration

### 1. Create a New Django Project (if starting fresh)

```bash
# Create project
django-admin startproject myproject
cd myproject

# Copy image_gallery app into the project
# (Copy the entire image_gallery folder here)
```

### 2. Configure settings.py

```python
# myproject/settings.py

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'your-secret-key-here'
DEBUG = True
ALLOWED_HOSTS = []

# Add image_gallery to installed apps
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    'image_gallery',  # <-- ADD THIS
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

ROOT_URLCONF = 'myproject.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'django.template.context_processors.media',  # <-- ADD THIS
            ],
        },
    },
]

WSGI_APPLICATION = 'myproject.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# Static files
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# Media files - ADD THESE
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# File upload settings - ADD THESE
FILE_UPLOAD_MAX_MEMORY_SIZE = 5242880  # 5MB
DATA_UPLOAD_MAX_MEMORY_SIZE = 5242880

# Login settings - ADD THESE
LOGIN_URL = '/accounts/login/'
LOGIN_REDIRECT_URL = '/gallery/'
LOGOUT_REDIRECT_URL = '/'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Message tags for Bootstrap - ADD THIS
from django.contrib.messages import constants as messages
MESSAGE_TAGS = {
    messages.ERROR: 'danger',
}
```

### 3. Configure urls.py

```python
# myproject/urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView

urlpatterns = [
    # Admin site
    path('admin/', admin.site.urls),
    
    # Authentication URLs (login, logout, etc.)
    path('accounts/', include('django.contrib.auth.urls')),
    
    # Image gallery URLs
    path('', include('image_gallery.urls')),
    
    # Optional: Redirect root to gallery
    # path('', RedirectView.as_view(url='/gallery/', permanent=False)),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
```

### 4. Install Dependencies

```bash
pip install Django>=4.0 Pillow>=10.0
```

### 5. Run Migrations

```bash
# Create migrations for image_gallery
python manage.py makemigrations image_gallery

# Apply all migrations
python manage.py migrate
```

### 6. Create Superuser

```bash
python manage.py createsuperuser
# Follow prompts to create admin user
```

### 7. Run Development Server

```bash
python manage.py runserver
```

### 8. Access the Application

- **Home/Gallery**: http://127.0.0.1:8000/gallery/
- **Upload**: http://127.0.0.1:8000/upload/
- **Admin**: http://127.0.0.1:8000/admin/
- **Login**: http://127.0.0.1:8000/accounts/login/

## File Locations Reference

### Where to find each file:

1. **Models** (`image_gallery/models.py`)
   - Defines UserImage model

2. **Views** (`image_gallery/views.py`)
   - upload_image: Handles image uploads
   - gallery: Displays user's images
   - delete_image: Deletes images

3. **Forms** (`image_gallery/forms.py`)
   - ImageUploadForm: Upload form with validation

4. **URLs** (`image_gallery/urls.py`)
   - App-specific URL patterns

5. **Templates** (`image_gallery/templates/image_gallery/`)
   - upload.html: Upload page
   - gallery.html: Gallery page

6. **Admin** (`image_gallery/admin.py`)
   - Admin interface configuration

7. **Tests** (`image_gallery/tests.py`)
   - Unit tests for the app

## Common Tasks

### Add a new user programmatically:
```bash
python manage.py shell
```
```python
from django.contrib.auth.models import User
User.objects.create_user('username', 'email@example.com', 'password')
```

### Check database:
```bash
python manage.py dbshell
```
```sql
SELECT * FROM image_gallery_userimage;
```

### Clear all images:
```bash
python manage.py shell
```
```python
from image_gallery.models import UserImage
UserImage.objects.all().delete()
```

### Create sample data:
```bash
python manage.py shell
```
```python
from django.contrib.auth.models import User
from image_gallery.models import UserImage
from django.core.files.uploadedfile import SimpleUploadedFile

user = User.objects.first()
image = UserImage.objects.create(
    user=user,
    image=SimpleUploadedFile('test.jpg', b'', content_type='image/jpeg'),
    caption='Test Image'
)
```

## Production Deployment Checklist

- [ ] Set DEBUG = False
- [ ] Configure ALLOWED_HOSTS
- [ ] Use PostgreSQL/MySQL instead of SQLite
- [ ] Set up cloud storage (AWS S3) for media files
- [ ] Configure HTTPS
- [ ] Set up proper logging
- [ ] Use environment variables for secrets
- [ ] Configure CORS if needed
- [ ] Set up backup system
- [ ] Configure monitoring
- [ ] Use Gunicorn/uWSGI as application server
- [ ] Use Nginx/Apache as reverse proxy
- [ ] Run collectstatic
- [ ] Set proper file permissions

## Environment Variables (Production)

Create a `.env` file:
```
SECRET_KEY=your-secret-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgres://user:password@localhost/dbname
AWS_ACCESS_KEY_ID=your-aws-key
AWS_SECRET_ACCESS_KEY=your-aws-secret
AWS_STORAGE_BUCKET_NAME=your-bucket
```

Use python-decouple or django-environ to load these.

## Next Steps

1. ✅ Follow the integration steps above
2. ✅ Run migrations
3. ✅ Create test users
4. ✅ Upload test images
5. ✅ Test all features
6. ✅ Customize templates/styles as needed
7. ✅ Add additional features if desired
8. ✅ Deploy to production

## Additional Resources

- Django Documentation: https://docs.djangoproject.com/
- Pillow Documentation: https://pillow.readthedocs.io/
- Bootstrap Documentation: https://getbootstrap.com/docs/
- Django Deployment Checklist: https://docs.djangoproject.com/en/stable/howto/deployment/checklist/
