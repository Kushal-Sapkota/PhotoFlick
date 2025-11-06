# Django Image Gallery - Quick Start

## 🎯 You're Here Because You Want to Test the Image Gallery

The `image_gallery` app is ready, but you need a Django project to run it in.

## 🚀 Quick Start (3 Steps)

### Step 1: Install Dependencies

```powershell
pip install Django Pillow
```

### Step 2: Run Setup Script

**Option A - PowerShell (Recommended):**
```powershell
.\setup.ps1
```

**Option B - Command Prompt:**
```cmd
setup.bat
```

**Option C - Manual:**
```powershell
# Create Django project
django-admin startproject myproject .

# Configure settings and URLs (see TESTING_GUIDE.md)

# Run migrations
python manage.py makemigrations image_gallery
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run server
python manage.py runserver
```

### Step 3: Open Browser

- **Upload**: http://127.0.0.1:8000/upload/
- **Gallery**: http://127.0.0.1:8000/gallery/
- **Admin**: http://127.0.0.1:8000/admin/

---

## 📁 What You Have

```
Django-1/
├── image_gallery/          ✅ Complete Django app (READY)
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── templates/
│   └── ...
├── TESTING_GUIDE.md        📖 Detailed testing instructions
├── setup.ps1               🚀 PowerShell setup script
└── setup.bat               🚀 Batch setup script
```

## 📁 What You Need

You need to create a Django **project** (not app) to run the image_gallery **app**:

```
Django-1/
├── myproject/              ⚠️ Need to create this
│   ├── settings.py         ⚠️ Configure this
│   └── urls.py             ⚠️ Configure this
├── manage.py               ⚠️ Will be created
└── db.sqlite3              ⚠️ Will be created
```

---

## 🔧 Configuration Required

After creating the Django project, you need to:

### 1. Edit `myproject/settings.py`

Add to `INSTALLED_APPS`:
```python
INSTALLED_APPS = [
    # ... default apps ...
    'image_gallery',  # ADD THIS
]
```

Add to end of file:
```python
import os
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
LOGIN_URL = '/accounts/login/'
LOGIN_REDIRECT_URL = '/gallery/'
```

### 2. Edit `myproject/urls.py`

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

---

## 📖 Documentation

- **[TESTING_GUIDE.md](TESTING_GUIDE.md)** - Complete setup and testing guide
- **[image_gallery/README.md](image_gallery/README.md)** - Full documentation
- **[image_gallery/QUICKSTART.md](image_gallery/QUICKSTART.md)** - Quick setup guide
- **[image_gallery/IMPLEMENTATION_GUIDE.md](image_gallery/IMPLEMENTATION_GUIDE.md)** - Implementation details

---

## ❓ Common Issues

### "No file or directory" when testing
➡️ You need to create a Django project first. Run `setup.ps1` or follow TESTING_GUIDE.md

### "django-admin: command not found"
➡️ Install Django: `pip install Django`

### "No module named 'PIL'"
➡️ Install Pillow: `pip install Pillow`

### "Can't find manage.py"
➡️ Create a Django project: `django-admin startproject myproject .`

---

## ✅ Features Included

- ✅ User authentication required
- ✅ Image upload with validation (5MB max, JPG/PNG/GIF/WebP)
- ✅ Optional captions
- ✅ Gallery with thumbnails
- ✅ Search functionality
- ✅ Pagination
- ✅ Delete images
- ✅ Responsive Bootstrap 5 UI
- ✅ Admin interface
- ✅ Production-ready code

---

## 🎓 What's the Difference?

**Django Project** = Container for your entire website
- Contains settings, URLs, WSGI config
- Created with: `django-admin startproject myproject`

**Django App** = Specific feature/module
- Contains models, views, templates
- Example: `image_gallery` (already provided)

**You have the app ✅, you need the project ⚠️**

---

## 💡 Next Steps

1. Run `setup.ps1` or `setup.bat`
2. Configure settings.py and urls.py
3. Run migrations
4. Create a test user
5. Upload images and test!

---

For detailed instructions, see **[TESTING_GUIDE.md](TESTING_GUIDE.md)**
