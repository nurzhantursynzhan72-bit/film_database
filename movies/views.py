from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import get_user_model  # Бұл жолды қосу
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Movie, Series, Favorite, Genre, Country
from .forms import MovieForm, SeriesForm

# User моделін алу
User = get_user_model()  # Бұл жол маңызды

def is_admin(user):
    return user.is_superuser

def home(request):
    # Жас ерекшелігіне сәйкес контент
    if request.user.is_authenticated:
        user_age_rating = request.user.age_rating
        age_order = {'0+': 0, '6+': 1, '12+': 2, '16+': 3, '18+': 4}
        user_age = age_order.get(user_age_rating, 4)
        
        allowed_ratings = []
        for rating, order in age_order.items():
            if order <= user_age:
                allowed_ratings.append(rating)
        
        recent_movies = Movie.objects.filter(age_rating__in=allowed_ratings).order_by('-created_at')[:6]
        recent_series = Series.objects.filter(age_rating__in=allowed_ratings).order_by('-created_at')[:6]
        top_movies = Movie.objects.filter(age_rating__in=allowed_ratings).order_by('-rating')[:4]
        top_series = Series.objects.filter(age_rating__in=allowed_ratings).order_by('-rating')[:4]
    else:
        recent_movies = Movie.objects.all().order_by('-created_at')[:6]
        recent_series = Series.objects.all().order_by('-created_at')[:6]
        top_movies = Movie.objects.all().order_by('-rating')[:4]
        top_series = Series.objects.all().order_by('-rating')[:4]
    
    # Статистика
    total_movies = Movie.objects.count()
    total_series = Series.objects.count()
    total_genres = Genre.objects.count()
    total_countries = Country.objects.count()
    total_users = User.objects.count()  # get_user_model() арқылы
    
    context = {
        'recent_movies': recent_movies,
        'recent_series': recent_series,
        'top_movies': top_movies,
        'top_series': top_series,
        'total_movies': total_movies,
        'total_series': total_series,
        'total_genres': total_genres,
        'total_countries': total_countries,
        'total_users': total_users,
    }
    return render(request, 'movies/home.html', context)


def movie_list(request):
    # Жас ерекшелігіне сәйкес
    if request.user.is_authenticated:
        user_age_rating = request.user.age_rating
        age_order = {'0+': 0, '6+': 1, '12+': 2, '16+': 3, '18+': 4}
        user_age = age_order.get(user_age_rating, 4)
        
        allowed_ratings = []
        for rating, order in age_order.items():
            if order <= user_age:
                allowed_ratings.append(rating)
        
        movies = Movie.objects.filter(age_rating__in=allowed_ratings).order_by('-created_at')
    else:
        movies = Movie.objects.all().order_by('-created_at')
    
    # Сүзгілер
    genre_filter = request.GET.get('genre')
    year_filter = request.GET.get('year')
    country_filter = request.GET.get('country')
    
    if genre_filter:
        movies = movies.filter(genres__id=genre_filter)
    if year_filter:
        movies = movies.filter(year=year_filter)
    if country_filter:
        movies = movies.filter(countries__id=country_filter)
    
    # Пайджинация
    paginator = Paginator(movies, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    genres = Genre.objects.all()
    countries = Country.objects.all()
    years = Movie.objects.values_list('year', flat=True).distinct().order_by('-year')
    
    context = {
        'page_obj': page_obj,
        'genres': genres,
        'countries': countries,
        'years': years,
    }
    return render(request, 'movies/movie_list.html', context)

def series_list(request):
    # Жас ерекшелігіне сәйкес
    if request.user.is_authenticated:
        user_age_rating = request.user.age_rating
        age_order = {'0+': 0, '6+': 1, '12+': 2, '16+': 3, '18+': 4}
        user_age = age_order.get(user_age_rating, 4)
        
        allowed_ratings = []
        for rating, order in age_order.items():
            if order <= user_age:
                allowed_ratings.append(rating)
        
        series = Series.objects.filter(age_rating__in=allowed_ratings).order_by('-created_at')
    else:
        series = Series.objects.all().order_by('-created_at')
    
    # Сүзгілер
    genre_filter = request.GET.get('genre')
    year_filter = request.GET.get('year')
    country_filter = request.GET.get('country')
    
    if genre_filter:
        series = series.filter(genres__id=genre_filter)
    if year_filter:
        series = series.filter(year=year_filter)
    if country_filter:
        series = series.filter(countries__id=country_filter)
    
    # Пайджинация
    paginator = Paginator(series, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    genres = Genre.objects.all()
    countries = Country.objects.all()
    years = Series.objects.values_list('year', flat=True).distinct().order_by('-year')
    
    context = {
        'page_obj': page_obj,
        'genres': genres,
        'countries': countries,
        'years': years,
    }
    return render(request, 'movies/series_list.html', context)

def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    
    # Жас ерекшелігін тексеру
    if request.user.is_authenticated:
        user_age_rating = request.user.age_rating
        age_order = {'0+': 0, '6+': 1, '12+': 2, '16+': 3, '18+': 4}
        user_age = age_order.get(user_age_rating, 4)
        movie_age = age_order.get(movie.age_rating, 4)
        
        if user_age < movie_age:
            messages.warning(request, 'Бұл контент сіздің жас ерекшелігіңізге сәйкес келмейді!')
            return redirect('home')
    
    is_favorite = False
    if request.user.is_authenticated:
        is_favorite = Favorite.objects.filter(user=request.user, movie=movie).exists()
    
    context = {
        'movie': movie,
        'is_favorite': is_favorite,
    }
    return render(request, 'movies/movie_detail.html', context)

def series_detail(request, pk):
    series = get_object_or_404(Series, pk=pk)
    
    # Жас ерекшелігін тексеру
    if request.user.is_authenticated:
        user_age_rating = request.user.age_rating
        age_order = {'0+': 0, '6+': 1, '12+': 2, '16+': 3, '18+': 4}
        user_age = age_order.get(user_age_rating, 4)
        series_age = age_order.get(series.age_rating, 4)
        
        if user_age < series_age:
            messages.warning(request, 'Бұл контент сіздің жас ерекшелігіңізге сәйкес келмейді!')
            return redirect('home')
    
    is_favorite = False
    if request.user.is_authenticated:
        is_favorite = Favorite.objects.filter(user=request.user, series=series).exists()
    
    context = {
        'series': series,
        'is_favorite': is_favorite,
    }
    return render(request, 'movies/series_detail.html', context)

@login_required
@user_passes_test(is_admin)
def movie_create(request):
    if request.method == 'POST':
        form = MovieForm(request.POST, request.FILES)
        if form.is_valid():
            movie = form.save()
            messages.success(request, f'"{movie.title}" фильмі сәтті қосылды!')
            return redirect('movie_detail', pk=movie.pk)
    else:
        form = MovieForm()
    
    context = {'form': form, 'title': 'Жаңа фильм қосу'}
    return render(request, 'movies/movie_form.html', context)

@login_required
@user_passes_test(is_admin)
def series_create(request):
    if request.method == 'POST':
        form = SeriesForm(request.POST, request.FILES)
        if form.is_valid():
            series = form.save()
            messages.success(request, f'"{series.title}" сериалы сәтті қосылды!')
            return redirect('series_detail', pk=series.pk)
    else:
        form = SeriesForm()
    
    context = {'form': form, 'title': 'Жаңа сериал қосу'}
    return render(request, 'movies/series_form.html', context)

@login_required
@user_passes_test(is_admin)
def movie_update(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    
    if request.method == 'POST':
        form = MovieForm(request.POST, request.FILES, instance=movie)
        if form.is_valid():
            form.save()
            messages.success(request, f'"{movie.title}" фильмі сәтті жаңартылды!')
            return redirect('movie_detail', pk=pk)
    else:
        form = MovieForm(instance=movie)
    
    context = {'form': form, 'title': 'Фильмді өзгерту', 'object': movie}
    return render(request, 'movies/movie_form.html', context)

@login_required
@user_passes_test(is_admin)
def series_update(request, pk):
    series = get_object_or_404(Series, pk=pk)
    
    if request.method == 'POST':
        form = SeriesForm(request.POST, request.FILES, instance=series)
        if form.is_valid():
            form.save()
            messages.success(request, f'"{series.title}" сериалы сәтті жаңартылды!')
            return redirect('series_detail', pk=pk)
    else:
        form = SeriesForm(instance=series)
    
    context = {'form': form, 'title': 'Сериалды өзгерту', 'object': series}
    return render(request, 'movies/series_form.html', context)

@login_required
@user_passes_test(is_admin)
def movie_delete(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    
    if request.method == 'POST':
        title = movie.title
        movie.delete()
        messages.success(request, f'"{title}" фильмі сәтті жойылды!')
        return redirect('movie_list')
    
    context = {'object': movie, 'type': 'фильм'}
    return render(request, 'movies/confirm_delete.html', context)

@login_required
@user_passes_test(is_admin)
def series_delete(request, pk):
    series = get_object_or_404(Series, pk=pk)
    
    if request.method == 'POST':
        title = series.title
        series.delete()
        messages.success(request, f'"{title}" сериалы сәтті жойылды!')
        return redirect('series_list')
    
    context = {'object': series, 'type': 'сериал'}
    return render(request, 'movies/confirm_delete.html', context)

@login_required
def toggle_favorite(request, content_type, pk):
    if content_type == 'movie':
        content = get_object_or_404(Movie, pk=pk)
        favorite, created = Favorite.objects.get_or_create(
            user=request.user,
            movie=content
        )
        if not created:
            favorite.delete()
            messages.success(request, f'"{content.title}" фильмі таңдаулылардан алынып тасталды')
        else:
            messages.success(request, f'"{content.title}" фильмі таңдаулыларға қосылды')
        return redirect('movie_detail', pk=pk)
    else:
        content = get_object_or_404(Series, pk=pk)
        favorite, created = Favorite.objects.get_or_create(
            user=request.user,
            series=content
        )
        if not created:
            favorite.delete()
            messages.success(request, f'"{content.title}" сериалы таңдаулылардан алынып тасталды')
        else:
            messages.success(request, f'"{content.title}" сериалы таңдаулыларға қосылды')
        return redirect('series_detail', pk=pk)

@login_required
def favorites(request):
    favorites = Favorite.objects.filter(user=request.user).order_by('-created_at')
    context = {'favorites': favorites}
    return render(request, 'movies/favorites.html', context)

def search(request):
    query = request.GET.get('q', '')
    
    # Жас ерекшелігіне сәйкес
    if request.user.is_authenticated:
        user_age_rating = request.user.age_rating
        age_order = {'0+': 0, '6+': 1, '12+': 2, '16+': 3, '18+': 4}
        user_age = age_order.get(user_age_rating, 4)
        
        allowed_ratings = []
        for rating, order in age_order.items():
            if order <= user_age:
                allowed_ratings.append(rating)
    else:
        allowed_ratings = ['0+', '6+', '12+', '16+', '18+']
    
    if query:
        movies = Movie.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(actors__icontains=query) |
            Q(directors__icontains=query),
            age_rating__in=allowed_ratings
        ).distinct()
        
        series = Series.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(actors__icontains=query) |
            Q(directors__icontains=query),
            age_rating__in=allowed_ratings
        ).distinct()
    else:
        movies = Movie.objects.filter(age_rating__in=allowed_ratings)[:10]
        series = Series.objects.filter(age_rating__in=allowed_ratings)[:10]
    
    context = {
        'query': query,
        'movies': movies,
        'series': series,
        'movies_count': movies.count(),
        'series_count': series.count(),
    }
    return render(request, 'movies/search.html', context)