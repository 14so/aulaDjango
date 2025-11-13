from django.contrib.auth.password_validation import password_changed
from django.shortcuts import render, redirect
from django.views.generic import TemplateView, ListView, CreateView, UpdateView, DeleteView
from meu_site.models import *
from meu_site.forms import Usuarioforms, FilmesForms
from django.urls import reverse_lazy


def login(request):
    print(request)
    if request.method == 'POST':
        email= request.POST.get('email')
        senha= request.POST.get('password')
        user= Usuario.objects.filter(email=email,senha=senha).first()
        print(f'\nusarios carregado;{user}')
        if user:
            print(f'login realizado com sucesso')
            return redirect('filmes')
        else:
            print(f'falha ao logar')
            context = {'msg_error':'Falha ao logar'}
            return render(request,'index.html',context=context)
    else:
        return render(request,'index.html')

class AlunosListview(ListView):
    model = Usuario
    template_name = 'aluno_list.html'
    context_object_name = 'alunos'
    extra_context = {'form_titulo':'lista de usuarios'}
class AlunoCreate(CreateView):
    form_class = Usuarioforms
    template_name = 'formulario.html'
    extra_context = {'form-titulo':'Cadastro usuario'}
    success_url=reverse_lazy('alunos')
class AlunoUpdate(UpdateView):
    model = Usuario
    fields = ['nome', 'email', 'senha']
    form_Class = Usuarioforms
    template_name = 'formulario.html'
    extra_context = {'form-titulo':'editar usuarios'}
    success_url=reverse_lazy('alunos')

class AlunoDelete(DeleteView):
    model = Usuario
    template_name = 'excluir_registro.html'
    context_object_name = 'registro'
    extra_context = {'form-titulo':'excluir usuários'}
    success_url = reverse_lazy('alunos')




class FilmesListview(ListView):
    model = Filme
    template_name = 'filme_list.html'
    context_object_name = 'filmes'
    extra_context = {'form_titulo':'Filmes'}


    def get_queryset(self):
        filter_val = self.request.GET.get('pesquisar', '')
        return Filme.objects.filter(titulo__contains=filter_val)

class FilmesAddicionar(CreateView):
    form_class = FilmesForms
    template_name = 'formulario.html'
    extra_context = {'form-titulo': 'Cadastro de filmes'}
    success_url = reverse_lazy('filmes')

class FilmesEditar(UpdateView):
    model = Filme
    form_class = FilmesForms
    template_name = 'formulario.html'
    extra_context = {'form-titulo':'editar filmes'}
    success_url=reverse_lazy('filmes')


class FilmesDelete(DeleteView):
    model = Filme
    form_class = FilmesForms
    template_name = 'excluir_registro.html'
    context_object_name = 'registro'
    extra_context = {'form-titulo':'excluir filmes'}
    success_url = reverse_lazy('filmes')

def Mostrar(request, pk):
    filme=Filme.objects.get(pk=pk)
    dados ={'filme':filme}
    return render(request, 'Filme_mostar.html', context=dados)

def curtir(request, pk):
    filme=Filme.objects.get(pk=pk)
    filme.curtida+=1
    filme.save()
    dados = {'filme': filme}
    return render(request,'Filme_mostar.html', context=dados)
