# users/views.py - ТҰРАКТЫ НҰСҚА
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib import messages
from django.contrib.auth.views import LoginView
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.http import HttpResponse
from .forms import CustomUserCreationForm, CustomAuthenticationForm

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Тіркелу сәтті аяқталды!')
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'users/register.html', {'form': form})

class CustomLoginView(LoginView):
    form_class = CustomAuthenticationForm
    template_name = 'users/login.html'
    
    def form_valid(self, form):
        messages.success(self.request, 'Сәтті кірдіңіз!')
        return super().form_valid(form)

def custom_logout(request):
    if request.method == 'POST':
        logout(request)
        messages.success(request, 'Сіз жүйеден сәтті шықтыңыз!')
        return redirect('home')
    else:
        return render(request, 'users/logout_confirm.html')

# UID кодтауын тексеру функциясы
def test_uid_encoding(request):
    """uidb64 кодтауын тексеру үшін"""
    from .models import CustomUser
    
    try:
        # Бірінші пайдаланушыны алу немесе жазбаша пайдаланушы жасау
        user = CustomUser.objects.first()
        
        if not user:
            # Егер пайдаланушы жоқ болса, мысалды жасау
            user = CustomUser.objects.create(
                username='testuser',
                email='test@example.com',
                age_rating='18+'
            )
            user.set_password('testpass123')
            user.save()
        
        # uidb64 жасау
        uid = urlsafe_base64_encode(force_bytes(user.pk))
        token = default_token_generator.make_token(user)
        
        return HttpResponse(f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>UID Encoding Test</title>
            <style>
                body {{ font-family: Arial, sans-serif; padding: 20px; }}
                .container {{ max-width: 800px; margin: 0 auto; }}
                .info {{ background-color: #f5f5f5; padding: 20px; border-radius: 5px; margin: 10px 0; }}
                .url {{ background-color: #e8f4f8; padding: 15px; border-radius: 5px; word-break: break-all; }}
                .test-btn {{ 
                    display: inline-block; 
                    background-color: #ffd700; 
                    color: #000; 
                    padding: 10px 20px; 
                    text-decoration: none; 
                    border-radius: 5px; 
                    font-weight: bold; 
                    margin: 10px 0;
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <h2>UID Encoding Test - КиноПоиск</h2>
                
                <div class="info">
                    <h3>Пайдаланушы ақпараты:</h3>
                    <p><strong>Пайдаланушы аты:</strong> {user.username}</p>
                    <p><strong>Email:</strong> {user.email}</p>
                    <p><strong>ID:</strong> {user.pk}</p>
                </div>
                
                <div class="info">
                    <h3>Кодталған мәндер:</h3>
                    <p><strong>UID (base64):</strong> {uid}</p>
                    <p><strong>Токен:</strong> {token}</p>
                </div>
                
                <div class="info">
                    <h3>Сынақ сілтемелері:</h3>
                    <div class="url">
                        <strong>Reset URL:</strong><br>
                        /users/password-reset-confirm/{uid}/{token}/
                    </div>
                    
                    <div class="url">
                        <strong>Толық URL:</strong><br>
                        http://127.0.0.1:8000/users/password-reset-confirm/{uid}/{token}/
                    </div>
                    
                    <div style="margin-top: 20px;">
                        <a href="http://127.0.0.1:8000/users/password-reset-confirm/{uid}/{token}/" 
                           class="test-btn" target="_blank">
                            Сілтемені сынау
                        </a>
                        <a href="/users/password-reset/" class="test-btn" style="background-color: #4CAF50; color: white;">
                            Пароль сброс бетіне өту
                        </a>
                    </div>
                </div>
                
                <div class="info">
                    <h3>Нұсқаулар:</h3>
                    <ol>
                        <li>"Сілтемені сынау" түймесін басыңыз</li>
                        <li>Егер бет ашыла алмаса, URL-ді қолмен көшіріңіз</li>
                        <li>Жаңа пароль енгізіңіз</li>
                    </ol>
                </div>
            </div>
        </body>
        </html>
        """)
    
    except Exception as e:
        return HttpResponse(f"""
        <div style="padding: 20px;">
            <h2>Қателік орын алды</h2>
            <p><strong>Қателік:</strong> {str(e)}</p>
            <p>Пайдаланушылар жоқ немесе база қатесі.</p>
            <a href="/admin/" style="color: #ffd700;">Админ панельге өту</a>
        </div>
        """)