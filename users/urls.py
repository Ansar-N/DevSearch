from django.urls import path
from . import views

urlpatterns = [
    path('allusers/', views.allusers, name='allusers'),
    path('users/', views.users, name='users'),
]
