from rest_framework import serializers
from .models import Tarefa


class TarefaSerializer(serializers.ModelSerializer):
    """
    Serializer para o modelo Tarefa.
    ModelSerializer gera automaticamente os campos
    com base no modelo, incluindo validacao.
    """

    class Meta:
        # Qual modelo este serializer representa
        model = Tarefa

        # Quais campos incluir na API
        # '__all__' inclui todos, mas e melhor ser explicito:
        fields = ['id', 'titulo', 'descricao', 'concluida', 'criado_em']

        # Campos que so podem ser lidos (nao aceitar no POST/PUT)
        read_only_fields = ['id', 'criado_em']

class TarefaSerializer(serializers.ModelSerializer):
    # Exibe o username do responsavel (somente leitura)
    responsavel = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Tarefa
        fields = ['id', 'titulo', 'descricao', 'concluida', 'criado_em', 'responsavel']
        read_only_fields = ['id', 'criado_em', 'responsavel']