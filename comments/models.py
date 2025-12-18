# comments/models.py
from django.db import models
from django.contrib.auth import get_user_model
from movies.models import Movie, Series

User = get_user_model()

class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пайдаланушы")
    content = models.TextField(verbose_name="Пікір")
    rating = models.IntegerField(
        choices=[(i, i) for i in range(1, 11)],
        default=5,
        verbose_name="Рейтинг (1-10)"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Фильм немесе сериал
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Фильм")
    series = models.ForeignKey(Series, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Сериал")
    
    class Meta:
        verbose_name = "Пікір"
        verbose_name_plural = "Пікірлер"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.content[:50]}"
    
    def get_content_object(self):
        return self.movie if self.movie else self.series