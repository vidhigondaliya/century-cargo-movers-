from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('', views.accounts_home, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    path('profile/', views.profile_view, name='profile'),
    path('redirect/', views.dashboard_redirect, name='dashboard_redirect'),
]
