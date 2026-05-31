from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Tarefa
from .serializers import TarefaSerializer


# ─── Generic Views com autenticacao (VERSAO FINAL) ───

class TarefaListCreate(generics.ListCreateAPIView):
    """
    GET  /api/tarefas/v3/ → Lista as tarefas do usuario logado
    POST /api/tarefas/v3/ → Cria uma tarefa vinculada ao usuario logado
    """

    serializer_class = TarefaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Tarefa.objects.filter(responsavel=self.request.user)

    def perform_create(self, serializer):
        serializer.save(responsavel=self.request.user)


class TarefaDetail(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/tarefas/v3/<pk>/
    PUT    /api/tarefas/v3/<pk>/
    PATCH  /api/tarefas/v3/<pk>/
    DELETE /api/tarefas/v3/<pk>/
    """

    serializer_class = TarefaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Tarefa.objects.filter(responsavel=self.request.user)#from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Tarefa
from .serializers import TarefaSerializer


# ─── Generic Views com autenticacao (VERSAO FINAL) ───

class TarefaListCreate(generics.ListCreateAPIView):
    """
    GET  /api/tarefas/v3/ → Lista as tarefas do usuario logado
    POST /api/tarefas/v3/ → Cria uma tarefa vinculada ao usuario logado
    """

    serializer_class = TarefaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Tarefa.objects.filter(responsavel=self.request.user)

    def perform_create(self, serializer):
        serializer.save(responsavel=self.request.user)


class TarefaDetail(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/tarefas/v3/<pk>/
    PUT    /api/tarefas/v3/<pk>/
    PATCH  /api/tarefas/v3/<pk>/
    DELETE /api/tarefas/v3/<pk>/
    """

    serializer_class = TarefaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Tarefa.objects.filter(responsavel=self.request.user)