# loja/urls.py
from django.urls import path
from .views import (ItemPerdidoViewSet, login_view, listar_itens, cadastro_view, esqueci_senha_view,
logout_view, criar_item_view, detalhe_item_view, editar_item_view, deletar_item_view)

from rest_framework.routers import DefaultRouter

# --- CONFIGURAÇÃO DA API ---
router = DefaultRouter()
router.register(r'itens', ItemPerdidoViewSet, basename='itemperdido')

# --- ROTAS HTML (Navegador) ---
urlpatterns = [
    # Rota da Lista (Home)
    path('', listar_itens, name='lista_itens'),
    
    # Rota da Tela de Login
    path('login/', login_view, name='login'), 
    path('cadastro/', cadastro_view, name='cadastro'), 
    path('esqueci-senha/', esqueci_senha_view, name='esqueci_senha'),
    path('logout/', logout_view, name='logout'),
    path('anunciar/', criar_item_view, name='anunciar_item'),
    path('item/<int:pk>/', detalhe_item_view, name='detalhe_item'),
    path('item/edit/<int:pk>/', editar_item_view, name='editar_item'),
    path('item/delete/<int:pk>/', deletar_item_view, name='deletar_item'),
]

# Adiciona as rotas da API (itens/)
urlpatterns += router.urls