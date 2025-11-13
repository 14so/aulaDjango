from django.contrib import admin

from meu_site.models import Usuario,Filme,Comentario
@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ['nome', 'email',]
@admin.register(Filme)
class FilmesAdmin(admin.ModelAdmin):
    list_display = ['titulo','ano_de_lancamento','curtida','categoria','capa_filmes','avalicao_IMDB']
@admin.register(Comentario)
class ComentariosAdmin(admin.ModelAdmin):
    list_display = ['texto', 'data']