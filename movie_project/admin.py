# movie_project/admin.py - ТЕК БІР ФАЙЛДА БАРЛЫҚ ТІРКЕУ

from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.admin import UserAdmin, GroupAdmin
from django.contrib.auth.models import Group

# Барлық модельдерді импорттау
from movies.models import Movie, Series, Genre, Country, Favorite
from users.models import CustomUser
from comments.models import Comment

# CustomUser формалары
from users.forms import CustomUserCreationForm, CustomUserChangeForm

# -------------------------------------------------------------------
# 1. АДМИН САЙТ КОНФИГУРАЦИЯСЫ
# -------------------------------------------------------------------
admin.site.site_header = _("QazaqFilm Админ")
admin.site.site_title = _("QazaqFilm Админ Панель")
admin.site.index_title = _("Басқару панелі")

# -------------------------------------------------------------------
# 2. ПАЙДАЛАНУШЫЛАР (Users)
# -------------------------------------------------------------------
@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    
    list_display = ('username', 'email', 'first_name', 'last_name', 'age_rating', 'is_staff')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'age_rating')
    search_fields = ('username', 'first_name', 'last_name', 'email')
    
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        (_('Жеке ақпарат'), {'fields': ('first_name', 'last_name', 'email', 'age_rating')}),
        (_('Рұқсаттар'), {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
        }),
        (_('Маңызды даталар'), {'fields': ('last_login', 'date_joined')}),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'password1', 'password2', 'email', 'age_rating', 'is_staff', 'is_active'),
        }),
    )

# -------------------------------------------------------------------
# 3. ФИЛЬМДЕР (Movies) - ТЕК БІР РЕТ
# -------------------------------------------------------------------
@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'year', 'rating', 'duration', 'age_rating', 'created_at')
    list_filter = ('genres', 'countries', 'year', 'age_rating')
    search_fields = ('title', 'description', 'actors', 'directors')
    filter_horizontal = ('genres', 'countries')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        (_('Негізгі ақпарат'), {
            'fields': ('title', 'description', 'poster', 'year', 'duration', 'rating')
        }),
        (_('Толық ақпарат'), {
            'fields': ('age_rating', 'genres', 'countries', 'actors', 'directors')
        }),
        (_('Уақыт белгілері'), {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

# -------------------------------------------------------------------
# 4. СЕРИАЛДАР (Series) - ТЕК БІР РЕТ
# -------------------------------------------------------------------
@admin.register(Series)
class SeriesAdmin(admin.ModelAdmin):
    list_display = ('title', 'year', 'seasons', 'rating', 'age_rating')
    list_filter = ('genres', 'countries', 'year', 'age_rating')
    search_fields = ('title', 'description', 'actors', 'directors')
    filter_horizontal = ('genres', 'countries')
    
    fieldsets = (
        (_('Негізгі ақпарат'), {
            'fields': ('title', 'description', 'poster', 'year', 'seasons', 'rating')
        }),
        (_('Толық ақпарат'), {
            'fields': ('age_rating', 'genres', 'countries', 'actors', 'directors')
        }),
    )

# -------------------------------------------------------------------
# 5. ЖАНРЛАР (Genres) - ТЕК БІР РЕТ
# -------------------------------------------------------------------
@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'movie_count', 'series_count')
    search_fields = ('name', 'description')
    
    def movie_count(self, obj):
        return obj.movie_set.count()
    movie_count.short_description = _('Фильмдер саны')
    
    def series_count(self, obj):
        return obj.series_set.count()
    series_count.short_description = _('Сериалдар саны')

# -------------------------------------------------------------------
# 6. ЕЛДЕР (Countries) - ТЕК БІР РЕТ
# -------------------------------------------------------------------
@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'movie_count', 'series_count')
    search_fields = ('name', 'code')
    
    def movie_count(self, obj):
        return obj.movie_set.count()
    movie_count.short_description = _('Фильмдер саны')
    
    def series_count(self, obj):
        return obj.series_set.count()
    series_count.short_description = _('Сериалдар саны')

# -------------------------------------------------------------------
# 7. ТАНДАУЛЫЛАР (Favorites) - ТЕК БІР РЕТ
# -------------------------------------------------------------------
@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('user', 'get_content_type', 'get_content_title', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'movie__title', 'series__title')
    
    def get_content_type(self, obj):
        if obj.movie:
            return _('Фильм')
        elif obj.series:
            return _('Сериал')
        return '-'
    get_content_type.short_description = _('Түрі')
    
    def get_content_title(self, obj):
        if obj.movie:
            return obj.movie.title
        elif obj.series:
            return obj.series.title
        return '-'
    get_content_title.short_description = _('Атауы')

# -------------------------------------------------------------------
# 8. ПІКІРЛЕР (Comments) - ТЕК БІР РЕТ
# -------------------------------------------------------------------
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'content_preview', 'rating', 'created_at', 'get_content_type')
    list_filter = ('rating', 'created_at')
    search_fields = ('content', 'user__username')
    
    def content_preview(self, obj):
        return obj.content[:50] + '...' if len(obj.content) > 50 else obj.content
    content_preview.short_description = _('Пікір')
    
    def get_content_type(self, obj):
        if obj.movie:
            return f"{_('Фильм')}: {obj.movie.title}"
        elif obj.series:
            return f"{_('Сериал')}: {obj.series.title}"
        return _('Белгісіз')
    get_content_type.short_description = _('Контент')

# -------------------------------------------------------------------
# 9. ГРУППАЛАР (Groups) - Егер қажет болса
# -------------------------------------------------------------------
admin.site.unregister(Group)  # Ескі тіркеуді жою

@admin.register(Group)
class CustomGroupAdmin(GroupAdmin):
    list_display = ('name', 'user_count')
    
    def user_count(self, obj):
        return obj.user_set.count()
    user_count.short_description = _('Пайдаланушылар саны')