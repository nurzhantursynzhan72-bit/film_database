# comments/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import Comment
from .forms import CommentForm
from movies.models import Movie, Series

@login_required
def add_comment(request, content_type, pk):
    if content_type == 'movie':
        content = get_object_or_404(Movie, pk=pk)
    else:
        content = get_object_or_404(Series, pk=pk)
    
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            
            if content_type == 'movie':
                comment.movie = content
            else:
                comment.series = content
            
            comment.save()
            messages.success(request, 'Пікіріңіз сәтті қосылды!')
            
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': True,
                    'user': comment.user.username,
                    'content': comment.content,
                    'rating': comment.rating,
                    'created_at': comment.created_at.strftime('%d.%m.%Y %H:%M')
                })
    
    return redirect(content.get_absolute_url() if hasattr(content, 'get_absolute_url') else 'home')

@login_required
def delete_comment(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    
    if comment.user != request.user and not request.user.is_superuser:
        messages.error(request, 'Сіз бұл пікірді жоя алмайсыз!')
        return redirect('home')
    
    if request.method == 'POST':
        comment.delete()
        messages.success(request, 'Пікір сәтті жойылды!')
    
    return redirect('home')