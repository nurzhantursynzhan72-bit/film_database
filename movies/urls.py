# movies/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('movies/', views.movie_list, name='movie_list'),
    path('movies/<int:pk>/', views.movie_detail, name='movie_detail'),
    path('movies/create/', views.movie_create, name='movie_create'),
    path('movies/<int:pk>/update/', views.movie_update, name='movie_update'),
    path('movies/<int:pk>/delete/', views.movie_delete, name='movie_delete'),
    path('series/', views.series_list, name='series_list'),
    path('series/<int:pk>/', views.series_detail, name='series_detail'),
    path('series/create/', views.series_create, name='series_create'),
    path('series/<int:pk>/update/', views.series_update, name='series_update'),
    path('series/<int:pk>/delete/', views.series_delete, name='series_delete'),
    path('favorite/<str:content_type>/<int:pk>/', views.toggle_favorite, name='toggle_favorite'),
    path('favorites/', views.favorites, name='favorites'),
    path('search/', views.search, name='search'),
]