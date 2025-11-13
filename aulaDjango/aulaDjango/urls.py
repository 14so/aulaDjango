"""
URL configuration for aulaDjango project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from meu_site import views
from meu_site.models import Usuario,Filme
from meu_site.views import *
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    # path('', login, name='home'),
    path('', auth_views.LoginView.as_view(template_name='index.html'), name='home'),

    path('alunos/', AlunosListview.as_view(), name='alunos'),
    path('addalunos/', AlunoCreate.as_view(), name='addalunos'),
    path('edit_aluno/<int:pk>/', AlunoUpdate.as_view(), name='editar'),
    path('remover_usuario/<int:pk>/', AlunoDelete.as_view(), name='remover'),
 #URLS de Filmes
    path('filmes/', FilmesListview.as_view(), name='filmes'),
    path('addfilmes/', FilmesAddicionar.as_view(), name='addfilmes'),
    path('edit_filme/<int:pk>/', FilmesEditar.as_view(), name='editfilmes'),
    path('remover_filme/<int:pk>/', FilmesDelete.as_view(), name='delfilmes'),
    path('mostrar/<int:pk>/', Mostrar, name='mostrar'),
    path('mostrar/curtir/<int:pk>/', curtir, name='curtir' ),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)