from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('dashboard/',views.dashboard, name='dashboard'),
    path('surveillance/',views.surveillance, name='surveillance'),
    path('notifications/',views.notifications, name='notifications'),
    path('predictions/',views.predictions, name='prediction'),
    
    path('process_image/',views.process_img, name='process_image'),
]