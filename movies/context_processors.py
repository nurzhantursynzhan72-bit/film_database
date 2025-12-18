# movies/context_processors.py
from .models import Movie, Series, Genre, Country

def stats_context(request):
    return {
        'total_movies': Movie.objects.count(),
        'total_series': Series.objects.count(),
        'total_genres': Genre.objects.count(),
        'total_countries': Country.objects.count(),
    }