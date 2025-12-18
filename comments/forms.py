# comments/forms.py
from django import forms
from .models import Comment

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content', 'rating']
        widgets = {
            'content': forms.Textarea(attrs={
                'rows': 3,
                'class': 'form-control',
                'placeholder': 'Пікіріңізді жазыңыз...'
            }),
            'rating': forms.Select(attrs={'class': 'form-control'})
        }
        labels = {
            'content': 'Пікір',
            'rating': 'Рейтинг'
        }