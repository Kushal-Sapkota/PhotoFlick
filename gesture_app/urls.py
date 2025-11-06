"""
URL configuration for gesture recognition app.
"""
from django.urls import path
from . import views

app_name = 'gesture_app'

urlpatterns = [
    path('', views.gesture_home, name='home'),
    path('capture/', views.capture_data_view, name='capture'),
    path('train/', views.train_model_view, name='train'),
    path('realtime/', views.realtime_view, name='realtime'),
    path('dataset/', views.view_dataset, name='dataset'),
    path('model-info/', views.model_info, name='model_info'),
    path('api/run-script/', views.run_script, name='run_script'),
]
