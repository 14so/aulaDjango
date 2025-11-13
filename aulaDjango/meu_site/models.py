from django.db import models
from django.contrib.auth.models import User


class Usuario(User):
    nome = models.CharField()
    # email = models.EmailField()
    # senha = models.CharField()


    def __str__(self):
        return f'{self.nome}'

class Filme(models.Model):
    # nome = models.CharField()
    titulo = models.CharField()
    ano_de_lancamento = models.IntegerField()
    curtida= models.IntegerField(null=True, blank=True)
    categoria = models.CharField()
    sinopse = models.TextField(null=True, blank=True)
    avalicao_IMDB = models.DecimalField(max_digits=2, decimal_places=1)
    capa_filmes= models.ImageField(upload_to="filmes")
    # curtidas = models.ManyToManyField(User, related_name='filmes_curtidos', blank=True)
    # def total_curtidas(self):
    #     return self.curtidas.count()

    def __str__(self):
        return self.titulo

class Comentario(models.Model):
    filme = models.ForeignKey(Filme, on_delete=models.DO_NOTHING)
    usuario = models.ForeignKey(Usuario, on_delete=models.DO_NOTHING)
    texto = models.TextField()
    data = models.DateTimeField()


    def __str__(self):
        return self.texto