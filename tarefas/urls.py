from django.urls import path
from . import views

urlpatterns = [
    path('v3/', views.TarefaListCreate.as_view(), name='tarefa-list'),
    path('v3/<int:pk>/', views.TarefaDetail.as_view(), name='tarefa-detail'),
]