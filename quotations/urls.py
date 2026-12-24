from django.urls import path
from . import views

app_name = 'quotations'

urlpatterns = [
    path('', views.home, name='home'),
]
