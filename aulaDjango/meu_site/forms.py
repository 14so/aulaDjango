from django import forms
from meu_site.models import Usuario,Filme

class Usuarioforms(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['nome', 'username', 'email','password']
        exclude = ["ativo"]  # campos que não serão exibidos
        labels = {'nome': 'Nome do Usuario'}  # configura o texto do label
        widgets = {
            'username': forms.TextInput(attrs={"class": "form-group form-control",
                                               'placeholder': 'informe seu nome',
                                               'title': 'Nome do Usuario'}),
            'nome': forms.TextInput(attrs=
                              {'class': 'form-group form-control',
                               'placeholder': 'informe o nome do usuario',
                               "title": "Your name"}),
            'email': forms.EmailInput(attrs=
                                    {'class': 'form-group form-control',
                                     'placeholder': 'informe seu email',
                                     "title": "Your email"}),
            'password': forms.PasswordInput(attrs=
                                           {'class': 'form-group form-control',
                                            'placeholder': 'informe sua senha',
                                            "title": "Your senha"})

        }
class FilmesForms(forms.ModelForm):
    class Meta:
        model = Filme
        fields = [ 'titulo', 'ano_de_lancamento','categoria','curtida','sinopse','avalicao_IMDB', 'capa_filmes']
        # exclude = ["ativo"]  # campos que não serão exibidos
        labels = {'titulo': 'Filme'}  # configura o texto do label
        widgets = {
            # 'nome': forms.TextInput(attrs=
            #                   {'class': 'form-group form-control',
            #                    'placeholder': 'informe o nome do filme',
            #                    "title": "filme"}),
            'titulo': forms.TextInput(attrs=
                                    {'class': 'form-group form-control',
                                     'placeholder': 'informe o título',
                                     "title": "titulo"}),
            'ano_de_lancamento': forms.TextInput(attrs=
                                           {'class': 'form-group form-control',
                                            'placeholder': 'informe seu ano de lancamento',
                                            "title": "ano de lancamento"}),
            'categoria': forms.TextInput(attrs=
                                    {'class': 'form-group form-control',
                                     'placeholder': 'informe sua categoria',
                                     "title": "Your categoria"}),
            'curtida': forms.NumberInput(attrs=
                                      {'class': 'form-group form-control',
                                       'placeholder': 'informe o sua cutidas',
                                       "title": "Your curtidas"}),
            'sinopse': forms.Textarea(attrs=
                                                     {'class': 'form-group form-control',
                                                      'placeholder': 'informe sua sinopse',
                                                      "title": "Your sinopse"}),
            'avalicao_IMDB': forms.TextInput(attrs=
                                         {'class': 'form-group form-control',
                                          'placeholder': 'informe a seu avalição',
                                          "title": "Your avaliação"}),

        }