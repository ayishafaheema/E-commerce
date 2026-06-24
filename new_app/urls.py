from django.urls import path

from new_app import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard', views.dashboard, name='dashboard'),
    path('Login', views.Login, name='Login'),
 
]