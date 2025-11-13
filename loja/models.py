# loja/models.py
from django.db import models
from django.contrib.auth.models import User

class ItemPerdido(models.Model):
    # Dicionário de Categorias (Pra deixar o Admin mais organizado)
    CATEGORIA_CHOICES = [
        ('CAL', 'Calçados (Par ou Ímpar)'),
        ('DOC', 'Documentos (RG, CPF, Título de Eleitor)'),
        ('SUS', 'Itens Suspeitos (Peruca, Óculos Escuros, Algema)'),
        ('ROU', 'Roupas (Camisa, Boné, Cueca, etc.)'),
        ('OUT', 'Outros (Celular, Chave, Lixo)'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    nome_item = models.CharField(max_length=150, verbose_name="Título do Anúncio")
    
    # 2. A História Bizarra
    # Onde a comédia acontece. Pode ser um texto longo.
    descricao_bizarra = models.TextField(verbose_name="História de Como Foi Achado")
    
    # 3. Categoria
    # Usa as opções que criamos lá em cima.
    categoria = models.CharField(
        max_length=3, 
        choices=CATEGORIA_CHOICES, 
        default='OUT',
        verbose_name="Categoria"
    )
    
    # 4. Local
    # Onde o item foi encontrado.
    local_achado = models.CharField(max_length=100, verbose_name="Local Exato do Encontro")
    
    # 5. Data de Criação
    # O Django salva a data e hora automaticamente.
    data_achado = models.DateTimeField(auto_now_add=True, verbose_name="Data de Registro")
    
    # 6. O Preço/Troca
    # Não é dinheiro, é a troca absurda.
    preco_de_troca = models.CharField(
        max_length=200, 
        verbose_name="Preço de Resgate (Ex: Um Pastel de Feira)"
    )
    
    # 7. Status do Item
    status_venda = models.CharField(
        max_length=20, 
        default='Disponível', 
        verbose_name="Status"
    )
    
    # 8. Link da Foto
    # Link para onde a foto bizarra está hospedada.
    url_foto = models.URLField(max_length=300, verbose_name="Link da Foto Bizarra")

    class Meta:
        verbose_name = "Item Perdido"
        verbose_name_plural = "Itens Perdidos"

    def __str__(self):
        # Isso facilita a leitura no painel Admin.
        return f"{self.nome_item} | Status: {self.status_venda}"