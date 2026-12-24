from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('services/', views.services, name='services'),
    path('workflow/', views.workflow, name='workflow'),
    path('track/', views.quick_track, name='quick_track'),
]
