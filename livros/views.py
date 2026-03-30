from django.shortcuts import render

from django.http import JsonResponse
from .models import Livro

def listar_livros(request):
    livros = Livro.objects.all().values()
    return JsonResponse(list(livros), safe=False)

def listar_livros_lidos(request):
    livros = Livro.objects.filter(status='LIDO').values()
    return JsonResponse(list(livros), safe=False)
