"""
Views for gesture recognition tools.
Provides web interface to run capture, train, and realtime gesture recognition.
"""
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, StreamingHttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
import os
import subprocess
import json
import sys


@login_required
def gesture_home(request):
    """Main dashboard for gesture recognition tools."""
    context = {
        'page_title': 'Gesture Recognition Tools',
    }
    return render(request, 'gesture_app/home.html', context)


@login_required
def capture_data_view(request):
    """View for capturing gesture data - launches the Python script."""
    if request.method == 'POST':
        # Launch the capture script
        script_path = os.path.join('gesture_app', 'capture_data.py')
        # Use 'python' command which points to Python 3.12 (compatible with mediapipe)
        python_exe = 'python'
        
        try:
            # Run script in a new terminal window
            if os.name == 'nt':  # Windows
                subprocess.Popen(['start', 'cmd', '/k', python_exe, script_path], shell=True)
            else:  # Unix/Linux/Mac
                subprocess.Popen(['gnome-terminal', '--', python_exe, script_path])
            
            messages.success(request, 'Capture tool launched! Check the new window.')
        except Exception as e:
            messages.error(request, f'Error launching capture tool: {str(e)}')
        
        return redirect('gesture_app:capture')
    
    context = {
        'page_title': 'Capture Gesture Data',
        'script_name': 'capture_data.py',
    }
    return render(request, 'gesture_app/capture.html', context)


@login_required
def train_model_view(request):
    """View for training gesture recognition model - launches the Python script."""
    if request.method == 'POST':
        # Launch the training script
        script_path = os.path.join('gesture_app', 'train_classifier.py')
        # Use 'python' command which points to Python 3.12 (compatible with mediapipe)
        python_exe = 'python'
        
        try:
            # Run script in a new terminal window
            if os.name == 'nt':  # Windows
                subprocess.Popen(['start', 'cmd', '/k', python_exe, script_path], shell=True)
            else:  # Unix/Linux/Mac
                subprocess.Popen(['gnome-terminal', '--', python_exe, script_path])
            
            messages.success(request, 'Training tool launched! Check the new window.')
        except Exception as e:
            messages.error(request, f'Error launching training tool: {str(e)}')
        
        return redirect('gesture_app:train')
    
    context = {
        'page_title': 'Train Gesture Model',
        'script_name': 'train_classifier.py',
    }
    return render(request, 'gesture_app/train.html', context)


@login_required
def realtime_view(request):
    """View for realtime gesture recognition - launches the Python script."""
    if request.method == 'POST':
        # Launch the realtime app script
        script_path = os.path.join('gesture_app', 'realtime_app.py')
        # Use 'python' command which points to Python 3.12 (compatible with mediapipe)
        python_exe = 'python'
        
        try:
            # Run script in a new terminal window, passing username as argument
            username = request.user.username
            if os.name == 'nt':  # Windows
                subprocess.Popen(['start', 'cmd', '/k', python_exe, script_path, username], shell=True)
            else:  # Unix/Linux/Mac
                subprocess.Popen(['gnome-terminal', '--', python_exe, script_path, username])
            
            messages.success(request, 'Realtime app launched! Check the new window.')
        except Exception as e:
            messages.error(request, f'Error launching realtime app: {str(e)}')
        
        return redirect('gesture_app:realtime')
    
    context = {
        'page_title': 'Realtime Gesture Recognition',
        'script_name': 'realtime_app.py',
    }
    return render(request, 'gesture_app/realtime.html', context)


@login_required
@csrf_exempt
def run_script(request):
    """API endpoint to run Python scripts."""
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=400)
    
    try:
        data = json.loads(request.body)
        script_name = data.get('script')
        
        if script_name not in ['capture_data.py', 'train_classifier.py', 'realtime_app.py']:
            return JsonResponse({'error': 'Invalid script'}, status=400)
        
        script_path = os.path.join('gesture_app', script_name)
        
        if not os.path.exists(script_path):
            return JsonResponse({'error': f'Script not found: {script_path}'}, status=404)
        
        return JsonResponse({
            'message': f'Script {script_name} ready to run',
            'instructions': 'This script requires camera access. Please run it locally from terminal.',
            'command': f'python {script_path}'
        })
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@login_required
def view_dataset(request):
    """View the captured dataset."""
    csv_path = 'dataset/hand_gesture_landmarks.csv'
    
    if not os.path.exists(csv_path):
        context = {
            'page_title': 'View Dataset',
            'error': 'No dataset found. Please capture data first.',
        }
        return render(request, 'gesture_app/dataset.html', context)
    
    import pandas as pd
    df = pd.read_csv(csv_path)
    
    context = {
        'page_title': 'View Dataset',
        'total_samples': len(df),
        'labels': df['label'].value_counts().to_dict() if 'label' in df.columns else {},
        'columns': list(df.columns),
        'sample_data': df.head(10).to_html(classes='table table-striped table-sm', index=False),
    }
    return render(request, 'gesture_app/dataset.html', context)


@login_required
def model_info(request):
    """View model information and status."""
    model_path = 'models/gesture_rf.pkl'
    labels_path = 'models/labels_inv.json'
    
    model_exists = os.path.exists(model_path)
    labels_exists = os.path.exists(labels_path)
    
    labels = {}
    if labels_exists:
        with open(labels_path, 'r') as f:
            labels = json.load(f)
    
    context = {
        'page_title': 'Model Information',
        'model_exists': model_exists,
        'labels_exists': labels_exists,
        'labels': labels,
        'model_path': model_path,
    }
    return render(request, 'gesture_app/model_info.html', context)
