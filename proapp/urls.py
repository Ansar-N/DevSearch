from django.urls import path
from . import views

urlpatterns = [
    path('projects', views.projects,name='projects'),
    path('project/<str:i>',views.project,name='singleproject'),
    path('createproject/',views.createproject,name='createproject'),
    path('edit/<str:i>',views.edit,name='update'),
    path('delete/<str:i>',views.delete,name='delete'),
    path('',views.main,name='home')
]
