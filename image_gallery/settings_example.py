"""
Example Django settings configuration for image gallery.
Copy these settings to your main settings.py file.

NOTE: This is a REFERENCE file with code snippets.
It should NOT be run directly. Copy the relevant sections to your actual settings.py
"""

# type: ignore
# pylint: skip-file

# ============================================
# INSTALLED_APPS Configuration
# ============================================
# Add 'image_gallery' to your INSTALLED_APPS

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Your apps
    'image_gallery',  # <-- Add this line
]


# ============================================
# MEDIA FILES Configuration
# ============================================
# Add these settings for handling uploaded images

import os
from pathlib import Path

# Define BASE_DIR if not already defined
BASE_DIR = Path(__file__).resolve().parent.parent

# URL that handles the media served from MEDIA_ROOT
MEDIA_URL = '/media/'

# Absolute filesystem path to the directory that will hold user-uploaded files
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')


# ============================================
# FILE UPLOAD Configuration
# ============================================
# Optional: Set maximum file upload sizes

# Maximum size in bytes for files uploaded in memory (5MB)
FILE_UPLOAD_MAX_MEMORY_SIZE = 5242880  # 5MB = 5 * 1024 * 1024 bytes

# Maximum size in bytes for all request data (5MB)
DATA_UPLOAD_MAX_MEMORY_SIZE = 5242880


# ============================================
# AUTHENTICATION Configuration
# ============================================
# Optional: Configure login/logout behavior

# URL to redirect users to for login
LOGIN_URL = '/accounts/login/'

# URL to redirect after successful login
LOGIN_REDIRECT_URL = '/gallery/'

# URL to redirect after logout
LOGOUT_REDIRECT_URL = '/'


# ============================================
# TEMPLATES Configuration
# ============================================
# Ensure 'django.template.context_processors.media' is in context_processors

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
                'django.template.context_processors.media',  # <-- Add this line for MEDIA_URL
            ],
        },
    },
]


# ============================================
# MESSAGES Configuration
# ============================================
# Optional: Configure Django messages to work with Bootstrap

from django.contrib.messages import constants as messages

MESSAGE_TAGS = {
    messages.DEBUG: 'debug',
    messages.INFO: 'info',
    messages.SUCCESS: 'success',
    messages.WARNING: 'warning',
    messages.ERROR: 'danger',  # Bootstrap uses 'danger' instead of 'error'
}


# ============================================
# PRODUCTION SETTINGS
# ============================================
# Uncomment and configure these for production deployment

# DEBUG = False
# ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']

# Security settings for HTTPS
# SECURE_SSL_REDIRECT = True
# SESSION_COOKIE_SECURE = True
# CSRF_COOKIE_SECURE = True
# SECURE_BROWSER_XSS_FILTER = True
# SECURE_CONTENT_TYPE_NOSNIFF = True
# X_FRAME_OPTIONS = 'DENY'

# HTTPS Strict Transport Security
# SECURE_HSTS_SECONDS = 31536000  # 1 year
# SECURE_HSTS_INCLUDE_SUBDOMAINS = True
# SECURE_HSTS_PRELOAD = True


# ============================================
# STATIC FILES Configuration
# ============================================
# Ensure static files are properly configured

STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# Optional: Additional directories for static files
# STATICFILES_DIRS = [
#     os.path.join(BASE_DIR, 'static'),
# ]


# ============================================
# DATABASE Configuration (Example)
# ============================================
# Default: SQLite (good for development)

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Optional: PostgreSQL (recommended for production)
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.postgresql',
#         'NAME': 'your_database_name',
#         'USER': 'your_database_user',
#         'PASSWORD': 'your_database_password',
#         'HOST': 'localhost',
#         'PORT': '5432',
#     }
# }


# ============================================
# CLOUD STORAGE Configuration (Optional)
# ============================================
# For production: Use AWS S3 or similar for media storage

# Install: pip install django-storages boto3

# AWS S3 Configuration
# AWS_ACCESS_KEY_ID = 'your-access-key-id'
# AWS_SECRET_ACCESS_KEY = 'your-secret-access-key'
# AWS_STORAGE_BUCKET_NAME = 'your-bucket-name'
# AWS_S3_REGION_NAME = 'us-east-1'  # Change to your region
# AWS_S3_CUSTOM_DOMAIN = f'{AWS_STORAGE_BUCKET_NAME}.s3.amazonaws.com'
# AWS_DEFAULT_ACL = 'public-read'
# AWS_S3_OBJECT_PARAMETERS = {
#     'CacheControl': 'max-age=86400',
# }

# Storage backends
# DEFAULT_FILE_STORAGE = 'storages.backends.s3boto3.S3Boto3Storage'
# STATICFILES_STORAGE = 'storages.backends.s3boto3.S3StaticStorage'

# Update MEDIA_URL for S3
# MEDIA_URL = f'https://{AWS_S3_CUSTOM_DOMAIN}/media/'
