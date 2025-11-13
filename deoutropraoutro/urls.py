# deoutropraoutro/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # 1. Rota VAZIA ("/") - Aponta para as URLs do app 'loja' (página inicial)
    path('', include('loja.urls')), 
    
    # 2. Rota de Admin
    path('admin/', admin.site.urls),
    
    # OBS: A rota 'api/' já está inclusa no 'loja.urls'
]