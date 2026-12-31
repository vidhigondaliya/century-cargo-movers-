from django.urls import path
from . import views

app_name = 'administration'

urlpatterns = [
    path('', views.home, name='home'),
    path('inquiries/', views.inquiries, name='inquiries'),
]
