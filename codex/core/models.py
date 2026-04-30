from django.db import models

# Create your models here.
''' 
Escrever o model Nota em core/models.py:
titulo, conteudo, tipo (personagem/universo/cena/evento),
criado_em, editado_em
'''
class Nota(models.Model):
    TIPOS = [
        ('universo', 'Universo'),
        ('personagem', 'Personagem'),
        ('objeto', 'Objeto'),
        ('local', 'Local')
        ('grupo', 'Grupo')
        ('evento', 'Evento')
        ('cena', 'Cena')
        ('capitulo', 'Capítulo')
    ]

    nome = models.CharField('Nome', max_length=200, verbose_name="Nome")
    descricao = models.TextField(help_text=f'Escreva a descrição de {nome}.', verbose_name="Descrição")
    tipo = models.CharField(max_length=20, choices=TIPOS)

    def __str__(self):
        return (self.tipo, self.nome)

    class Meta:
        verbose_name = "Nota"
        verbose_name_plural = "Notas"
        ordering = ['tipo', 'nome']