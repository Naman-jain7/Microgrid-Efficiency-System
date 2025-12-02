from django.contrib import admin
from django.urls import path, include
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('dashboard/',views.dashboard, name='dashboard'),
    path('api/chart-data/',views.get_chart_data, name='chart_data_api'),
    path('surveillance/',views.surveillance, name='surveillance'),
    path('notifications/',views.notifications, name='notifications'),
    path('predictions/',views.predictions, name='prediction'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)