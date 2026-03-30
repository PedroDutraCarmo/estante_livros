from django.urls import path
from .views import listar_livros, listar_livros_lidos

urlpatterns = [
    path('livros/', listar_livros),
    path('livros/lidos/', listar_livros_lidos),
]