# movies/admin.py
from django.contrib import admin
from .models import Movie, Series, Genre, Country, Favorite

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'year', 'rating', 'age_rating', 'created_at')
    list_filter = ('genres', 'countries', 'age_rating', 'year')
    search_fields = ('title', 'description', 'actors', 'directors')
    filter_horizontal = ('genres', 'countries')

@admin.register(Series)
class SeriesAdmin(admin.ModelAdmin):
    list_display = ('title', 'year', 'seasons', 'rating', 'age_rating')
    list_filter = ('genres', 'countries', 'age_rating')
    search_fields = ('title', 'description', 'actors', 'directors')
    filter_horizontal = ('genres', 'countries')

admin.site.register(Genre)
admin.site.register(Country)
admin.site.register(Favorite)