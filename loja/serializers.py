# loja/serializers.py

from rest_framework import serializers
from .models import ItemPerdido

# Usamos o ModelSerializer para transformar nosso Model em JSON
class ItemPerdidoSerializer(serializers.ModelSerializer):
    class Meta:
        # Aponta para o Model que queremos empacotar
        model = ItemPerdido
        
        # Indica todos os campos do Model que devem virar JSON
        # O '__all__' pega todos os campos de uma vez, incluindo os novos
        fields = '__all__'