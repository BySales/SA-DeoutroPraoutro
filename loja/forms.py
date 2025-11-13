# loja/forms.py
from django import forms
from .models import ItemPerdido

# O Django ModelForm cria o formulário automaticamente baseado no seu Model
class ItemPerdidoForm(forms.ModelForm):
    class Meta:
        model = ItemPerdido
        
        # Campos que o usuário vai preencher no formulário
        fields = [
            'nome_item',
            'descricao_bizarra',
            'categoria',
            'local_achado',
            'preco_de_troca',
            'url_foto'
        ]
        
        # Opcional: Personalizar o texto das labels no HTML
        labels = {
            'nome_item': 'Nome do Item (Ex: Meia Chulé)',
            'descricao_bizarra': 'Conte a História do Achado (Detalhes épicos!)',
            'local_achado': 'Onde achou? (Ex: Próximo à lixeira da cantina)',
            'preco_de_troca': 'Preço/Troca (Ex: Um salgado e um abraço)',
            'url_foto': 'Link da Foto (Hospede e coloque o link)',
        }