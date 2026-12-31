from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('service-areas/', views.service_areas, name='service_areas'),
    path('contact/', views.contact, name='contact'),
    path('request-quote/', views.request_quote, name='request_quote'),
    path('workflow/', views.workflow, name='workflow'),
    path('track/', views.quick_track, name='quick_track'),
]
