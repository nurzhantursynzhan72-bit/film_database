# users/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    AGE_RATING_CHOICES = [
        ('0+', '0+ (Барлық жас топтары үшін)'),
        ('6+', '6+ (6 жасқа толғандар үшін)'),
        ('12+', '12+ (12 жасқа толғандар үшін)'),
        ('16+', '16+ (16 жасқа толғандар үшін)'),
        ('18+', '18+ (18 жасқа толғандар үшін)'),
    ]
    
    age_rating = models.CharField(
        max_length=3,
        choices=AGE_RATING_CHOICES,
        default='18+',
        verbose_name='Жас ерекшелігі'
    )
    
    def __str__(self):
        return self.username