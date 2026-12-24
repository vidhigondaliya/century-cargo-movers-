from django.urls import path
from . import views

app_name = 'transport_requests'

urlpatterns = [
    path('', views.home, name='home'),
]
