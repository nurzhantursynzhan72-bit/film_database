# movies/models.py
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from users.models import CustomUser
import os  # os модулін импорттау қажет

class Genre(models.Model):
    name = models.CharField(max_length=100, verbose_name="Жанр атауы")
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Жанр"
        verbose_name_plural = "Жанрлар"

class Country(models.Model):
    name = models.CharField(max_length=100, verbose_name="Ел атауы")
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Ел"
        verbose_name_plural = "Елдер"

class Movie(models.Model):
    AGE_RATING_CHOICES = [
        ('0+', '0+'),
        ('6+', '6+'),
        ('12+', '12+'),
        ('16+', '16+'),
        ('18+', '18+'),
    ]
    
    title = models.CharField(max_length=255, verbose_name="Атауы")
    description = models.TextField(verbose_name="Сипаттама")
    year = models.IntegerField(verbose_name="Жылы")
    duration = models.IntegerField(verbose_name="Ұзақтығы (минут)")
    age_rating = models.CharField(
        max_length=3,
        choices=AGE_RATING_CHOICES,
        verbose_name="Жас ерекшелігі"
    )
    poster = models.ImageField(upload_to='posters/', verbose_name="Обложка")
    trailer = models.FileField(
        upload_to='trailers/',
        verbose_name="Трейлер файлы",
        blank=True,
        null=True,
        help_text="MP4, AVI, MKV немесе MOV форматтары"
    )
    rating = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(10)],
        default=0,
        verbose_name="Рейтинг"
    )
    genres = models.ManyToManyField(Genre, verbose_name="Жанрлар")
    countries = models.ManyToManyField(Country, verbose_name="Елдер")
    actors = models.TextField(verbose_name="Актерлер", help_text="Актерлердің аттарын үтір арқылы бөліңіз")
    directors = models.TextField(verbose_name="Режиссерлер", help_text="Режиссерлердің аттарын үтір арқылы бөліңіз")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('movie_detail', kwargs={'pk': self.pk})
    
    def get_comments(self):
        from comments.models import Comment
        return Comment.objects.filter(movie=self).order_by('-created_at')
    
    def get_average_rating_from_comments(self):
        comments = self.get_comments()
        if comments:
            total = sum(comment.rating for comment in comments)
            return round(total / len(comments), 1)
        return 0
    
    def get_file_extension(self):
        """Файл кеңейтімін алу"""
        if self.trailer:
            # os импортталған
            return os.path.splitext(self.trailer.name)[1][1:].lower()
        return None
    
    def is_video_supported(self):
        """Видео форматы қолдаулы ма"""
        if not self.trailer:
            return False
        ext = self.get_file_extension()
        return ext in ['mp4', 'avi', 'mkv', 'mov', 'webm']
    
    def get_trailer_display_name(self):
        """Трейлерді көрсету үшін аты"""
        if self.trailer:
            name = self.trailer.name
            # "trailers/" бөлігін жою
            if name.startswith('trailers/'):
                return name[9:]
            return name
        return ""
    
    class Meta:
        verbose_name = "Фильм"
        verbose_name_plural = "Фильмдер"
        ordering = ['-created_at']

class Series(models.Model):
    AGE_RATING_CHOICES = [
        ('0+', '0+'),
        ('6+', '6+'),
        ('12+', '12+'),
        ('16+', '16+'),
        ('18+', '18+'),
    ]
    
    title = models.CharField(max_length=255, verbose_name="Атауы")
    description = models.TextField(verbose_name="Сипаттама")
    year = models.IntegerField(verbose_name="Жылы")
    duration = models.IntegerField(verbose_name="Бөлім ұзақтығы (минут)")
    age_rating = models.CharField(
        max_length=3,
        choices=AGE_RATING_CHOICES,
        verbose_name="Жас ерекшелігі"
    )
    poster = models.ImageField(upload_to='posters/', verbose_name="Обложка")
    trailer = models.FileField(
        upload_to='trailers/',
        verbose_name="Трейлер файлы",
        blank=True,
        null=True,
        help_text="MP4, AVI, MKV немесе MOV форматтары"
    )
    rating = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(10)],
        default=0,
        verbose_name="Рейтинг"
    )
    genres = models.ManyToManyField(Genre, verbose_name="Жанрлар")
    countries = models.ManyToManyField(Country, verbose_name="Елдер")
    actors = models.TextField(verbose_name="Актерлер", help_text="Актерлердің аттарын үтір арқылы бөліңіз")
    directors = models.TextField(verbose_name="Режиссерлер", help_text="Режиссерлердің аттарын үтір арқылы бөліңіз")
    seasons = models.IntegerField(default=1, verbose_name="Маусымдар саны")
    episodes = models.IntegerField(default=1, verbose_name="Бөлімдер саны")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('series_detail', kwargs={'pk': self.pk})
    
    def get_comments(self):
        from comments.models import Comment
        return Comment.objects.filter(series=self).order_by('-created_at')
    
    def get_average_rating_from_comments(self):
        comments = self.get_comments()
        if comments:
            total = sum(comment.rating for comment in comments)
            return round(total / len(comments), 1)
        return 0
    
    def get_file_extension(self):
        """Файл кеңейтімін алу"""
        if self.trailer:
            # os импортталған
            return os.path.splitext(self.trailer.name)[1][1:].lower()
        return None
    
    def is_video_supported(self):
        """Видео форматы қолдаулы ма"""
        if not self.trailer:
            return False
        ext = self.get_file_extension()
        return ext in ['mp4', 'avi', 'mkv', 'mov', 'webm']
    
    def get_trailer_display_name(self):
        """Трейлерді көрсету үшін аты"""
        if self.trailer:
            name = self.trailer.name
            # "trailers/" бөлігін жою
            if name.startswith('trailers/'):
                return name[9:]
            return name
        return ""
    
    class Meta:
        verbose_name = "Сериал"
        verbose_name_plural = "Сериалдар"
        ordering = ['-created_at']

class Favorite(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, verbose_name="Пайдаланушы")
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Фильм")
    series = models.ForeignKey(Series, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Сериал")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Таңдаулы"
        verbose_name_plural = "Таңдаулылар"
        unique_together = [['user', 'movie'], ['user', 'series']]
    
    def get_content(self):
        return self.movie if self.movie else self.series