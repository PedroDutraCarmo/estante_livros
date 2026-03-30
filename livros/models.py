from django.db import models

from django.db import models

class Livro(models.Model):
    STATUS_CHOICES = [
        ('LIDO', 'Lido'),
        ('LENDO', 'Lendo'),
        ('QUERO_LER', 'Quero Ler'),
    ]

    titulo = models.CharField(max_length=255)
    autor = models.CharField(max_length=255)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='QUERO_LER')
    data_adicao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo
