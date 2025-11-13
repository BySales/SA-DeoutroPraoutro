from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages 
from rest_framework import viewsets

from .models import ItemPerdido
from .serializers import ItemPerdidoSerializer
from .forms import ItemPerdidoForm
from django.http import HttpResponseForbidden

# --- VIEWSET DA API (Para Mobile/JSON) ---
class ItemPerdidoViewSet(viewsets.ModelViewSet):
    # API lista itens do MongoDB, ordenando pelo mais recente
    queryset = ItemPerdido.objects.all().order_by('-data_achado') 
    serializer_class = ItemPerdidoSerializer


# --- VIEWS HTML (Para Navegador Responsivo) ---

# 1. Lista de Itens (Home Page)
def listar_itens(request):
    itens = ItemPerdido.objects.all().order_by('-data_achado') 
    contexto = {'itens_na_loja': itens}
    return render(request, 'lista_itens.html', contexto) 

# 2. Tela de Login (Lógica de Autenticação)
def login_view(request):
    if request.user.is_authenticated:
        return redirect('lista_itens')

    if request.method == 'POST':
        email = request.POST.get('username') 
        senha = request.POST.get('password')

        user = authenticate(request, username=email, password=senha)

        if user is not None:
            login(request, user) 
            messages.success(request, f'Bem-vindo de volta, {user.username}!')
            return redirect('lista_itens') 
        else:
            messages.error(request, 'E-mail ou senha inválidos. Tente novamente.')
            return redirect('login') 

    return render(request, 'login.html')

# 3. Tela de Cadastro (Lógica de Criação de Usuário)
def cadastro_view(request):
    if request.user.is_authenticated:
        return redirect('lista_itens')

    if request.method == 'POST':
        email = request.POST.get('username') 
        senha = request.POST.get('password')
        senha_confirmacao = request.POST.get('password2')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Este e-mail já está em uso. Tente outro!')
            return redirect('cadastro')
            
        if senha != senha_confirmacao:
            messages.error(request, 'As senhas digitadas não coincidem.')
            return redirect('cadastro')
        
        if len(senha) < 8:
             messages.error(request, 'A senha deve ter pelo menos 8 caracteres.')
             return redirect('cadastro')
             
        try:
            user = User.objects.create_user(
                username=email,
                email=email,
                password=senha
            )
            user.save()
            
            user_autenticado = authenticate(request, username=email, password=senha)
            if user_autenticado is not None:
                login(request, user_autenticado)
                messages.success(request, 'Conta criada! Bem-vindo ao Perrengue Global!')
                return redirect('lista_itens')
            
        except Exception as e:
            messages.error(request, f'Erro ao criar conta. Tente novamente mais tarde.')
            return redirect('cadastro')

    return render(request, 'cadastro.html')

# 4. Rota de Logout (Sair)
def logout_view(request):
    logout(request) 
    messages.success(request, 'Você saiu da sua conta. Até mais!')
    return redirect('login') 


# 5. View para Criar/Postar um Novo Item (CRUD - C)
@login_required 
def criar_item_view(request):
    if request.method == 'POST':
        form = ItemPerdidoForm(request.POST) 
        
        if form.is_valid():
            item = form.save(commit=False)
            item.user = request.user # ATRIBUI O USUÁRIO LOGADO COMO DONO
            item.save() 
            messages.success(request, f'Anúncio "{item.nome_item}" criado com sucesso!')
            return redirect('lista_itens') 
        else:
            messages.error(request, 'Corrija os erros do formulário antes de postar.')
            
    else:
        form = ItemPerdidoForm()
        
    contexto = {'form': form}
    return render(request, 'criar_item.html', contexto)


# 6. View para Editar/Atualizar um Item (CRUD - U)
@login_required
def editar_item_view(request, pk):
    item = get_object_or_404(ItemPerdido, pk=pk)
    
    # VERIFICAÇÃO DE DONO (SEGURANÇA!)
    if item.user != request.user:
        messages.error(request, 'Você não tem permissão para editar este anúncio.')
        return redirect('detalhe_item', pk=item.pk)

    if request.method == 'POST':
        form = ItemPerdidoForm(request.POST, instance=item) 
        
        if form.is_valid():
            form.save() 
            messages.success(request, 'Anúncio atualizado com sucesso!')
            return redirect('detalhe_item', pk=item.pk)
        
    else:
        form = ItemPerdidoForm(instance=item)
        
    contexto = {'form': form, 'item': item}
    return render(request, 'criar_item.html', contexto) # Reutilizamos o template


# 7. View de Detalhes do Item (CRUD - R)
def detalhe_item_view(request, pk):
    item = get_object_or_404(ItemPerdido, pk=pk)
    
    contexto = {'item': item}
    return render(request, 'detalhe_item.html', contexto)


# 8. Tela de Esqueci a Senha (Placeholder)
def esqueci_senha_view(request):
    # Por enquanto, só renderiza o HTML. A lógica real requer servidor de e-mail.
    return render(request, 'esqueci_senha.html')

@login_required
def editar_item_view(request, pk):
    # 1. Busca o item ou retorna 404
    item = get_object_or_404(ItemPerdido, pk=pk)
    
    # 2. VERIFICAÇÃO DE DONO (SEGURANÇA!)
    if item.user != request.user:
        messages.error(request, 'Você não tem permissão para editar este anúncio.')
        return redirect('detalhe_item', pk=item.pk)

    # Se o formulário foi enviado (POST)
    if request.method == 'POST':
        # Instancia o formulário com os novos dados E o item existente
        form = ItemPerdidoForm(request.POST, instance=item) 
        
        if form.is_valid():
            form.save() # Salva as alterações no MongoDB
            messages.success(request, 'Anúncio atualizado com sucesso!')
            return redirect('detalhe_item', pk=item.pk)
        
    # Se for um GET, carrega o formulário com os dados atuais do item
    else:
        form = ItemPerdidoForm(instance=item)
        
    contexto = {'form': form, 'item': item}
    return render(request, 'criar_item.html', contexto) # Reutilizamos o template

@login_required 
def deletar_item_view(request, pk):
    item = get_object_or_404(ItemPerdido, pk=pk)

    # 1. VERIFICAÇÃO DE DONO (SEGURANÇA!)
    if item.user != request.user:
        messages.error(request, 'Você não tem permissão para excluir este anúncio.')
        return redirect('lista_itens')
        
    # 2. Ação de Deleção: SÓ aceita POST
    if request.method == 'POST':
        # Nota: O item.nome_item é usado aqui pois o objeto não existirá mais após a deleção
        nome_item_excluido = item.nome_item 
        item.delete() 
        messages.success(request, f'Anúncio "{nome_item_excluido}" excluído com sucesso!')
        return redirect('lista_itens') 

    # Se alguém tentar acessar /delete/10 com GET, redireciona para a lista.
    return redirect('lista_itens')