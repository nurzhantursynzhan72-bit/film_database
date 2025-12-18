# movies/forms.py
from django import forms
from .models import Movie, Series
import os 

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = '__all__'
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
            'year': forms.NumberInput(attrs={'class': 'form-control'}),
            'duration': forms.NumberInput(attrs={'class': 'form-control'}),
            'age_rating': forms.Select(attrs={'class': 'form-control'}),
            'poster': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'trailer': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': 'video/mp4,video/x-m4v,video/*'
            }),
            'rating': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
            'actors': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'directors': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'genres': forms.SelectMultiple(attrs={'class': 'form-control'}),
            'countries': forms.SelectMultiple(attrs={'class': 'form-control'}),
        }

class SeriesForm(forms.ModelForm):
    class Meta:
        model = Series
        fields = '__all__'
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
            'year': forms.NumberInput(attrs={'class': 'form-control'}),
            'duration': forms.NumberInput(attrs={'class': 'form-control'}),
            'age_rating': forms.Select(attrs={'class': 'form-control'}),
            'poster': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'trailer': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': 'video/mp4,video/x-m4v,video/*'
            }),
            'rating': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
            'actors': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'directors': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'genres': forms.SelectMultiple(attrs={'class': 'form-control'}),
            'countries': forms.SelectMultiple(attrs={'class': 'form-control'}),
            'seasons': forms.NumberInput(attrs={'class': 'form-control'}),
            'episodes': forms.NumberInput(attrs={'class': 'form-control'}),
        }