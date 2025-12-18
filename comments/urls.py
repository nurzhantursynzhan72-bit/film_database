# comments/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('comment/add/<str:content_type>/<int:pk>/', views.add_comment, name='add_comment'),
    path('comment/delete/<int:pk>/', views.delete_comment, name='delete_comment'),
]