# PhotoFlick - Image Gallery with Gesture Recognition

PhotoFlick is a web application that lets you manage your images online and edit them using hand gestures. It combines a traditional image gallery with real-time gesture recognition powered by computer vision.

## What This Project Does

This is a Django web app where you can upload images, organize them in galleries, and edit them using hand gestures captured through your webcam. Instead of clicking buttons to rotate or zoom, you use hand movements like pinching, waving, or making a fist.

## Quick Start

### Step 1: Install Dependencies

You need Python 3.12 or higher. Install the required packages:

```powershell
pip install Django Pillow
```

For gesture recognition features, you'll also need:
For gesture recognition features, you'll also need:

```powershell
pip install mediapipe opencv-python scikit-learn pandas
```

### Step 2: Set Up the Database

Run these commands to create the database tables:

```powershell
python manage.py migrate
python manage.py createsuperuser
```

The second command will ask you to create an admin account.

### Step 3: Start the Server

```powershell
python manage.py runserver
```

Then open your browser and go to:
- Main gallery: http://127.0.0.1:8000/gallery/
- Upload images: http://127.0.0.1:8000/upload/
- Admin panel: http://127.0.0.1:8000/admin/

## Main Features

**Image Gallery**
- Upload images with optional captions
- View all your images in a grid layout
- Download images anytime
- Delete images you don't want anymore
- Each user has their own private gallery

**Gesture Recognition**
- Capture hand gestures using your webcam
- Train a machine learning model to recognize your gestures
- Edit images in real-time using hand movements:
  - Fist gesture: Navigate to next image
  - V-sign: Rotate the image
  - Pinch: Zoom in or out
  - Open palm: Adjust brightness
- Edited images are automatically saved back to your gallery

**User Management**
- Register for a new account
- Login to access your gallery
- Each user's images are kept separate and private

## How the Gesture System Works

The gesture recognition has three main tools:

1. **Capture Tool** - Records your hand movements through the webcam and saves landmark data
2. **Training Tool** - Uses machine learning to learn your gesture patterns
3. **Realtime Editor** - Lets you edit images using the gestures you trained

You capture some examples of each gesture, train the model, and then you can control image editing just by moving your hands.

## Project Structure

The project has two main parts:

- `image_gallery/` - Handles user accounts, image uploads, and the gallery display
- `gesture_app/` - Contains the gesture recognition tools and scripts
- `media/images/` - Stores uploaded and edited images
- `templates/` - HTML templates for login and registration pages

## Technology Used

**Web Framework**
- Django 5.2.7 for the backend
- Bootstrap 5 for responsive design
- SQLite database for storing user data and image information

**Gesture Recognition**
- MediaPipe for detecting hand landmarks
- OpenCV for webcam access and image processing
- scikit-learn for training the gesture classifier

## Getting Started with Gestures

If you want to try the gesture editing:

1. Go to the Gesture Tools page from the navigation menu
2. Use the Capture Tool to record examples of four gestures (open palm, fist, pinch, v-sign)
3. Run the Training Tool to create your gesture model
4. Upload some images to your gallery
5. Launch the Realtime Editor and try controlling images with your hand movements

## Notes

- You need a working webcam for gesture features
- The gesture scripts use Python 3.12 (MediaPipe requirement)
- The main Django app runs on Python 3.13
- All user images are stored in the media/images folder
- The database file (db.sqlite3) contains user accounts and image metadata

## Documentation

- TESTING_GUIDE.md - Detailed setup and testing instructions
- image_gallery/QUICKSTART.md - Quick reference guide
- image_gallery/IMPLEMENTATION_GUIDE.md - Technical implementation details

## Common Issues

**"No module named 'PIL'"**
Install Pillow: `pip install Pillow`

**Gesture tools not working**
Make sure you have Python 3.12 installed and have installed the gesture requirements: `pip install mediapipe opencv-python scikit-learn pandas`

**Can't see uploaded images**
Check that the media/images folder exists and has proper permissions

**Webcam not detected**
The gesture tools need camera access. Check your browser/system permissions.

---

This project was built as a learning exercise combining web development with computer vision. Feel free to use it as a starting point for your own projects.
