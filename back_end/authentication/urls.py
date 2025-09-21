# authentication/urls.py

from django.contrib import admin
from django.urls import path, include
from . import views

app_name = 'authentication'


urlpatterns = [
    path('', views.landing_view, name='landing'),  # Landing page as root
    path('home/', views.home_view, name='home'),   # Home for authenticated users
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
]