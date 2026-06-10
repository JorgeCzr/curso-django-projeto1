"""
URL configuration for projeto project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.contrib import admin # Importa o módulo admin do Django, que é usado para criar uma interface de administração para o projeto
from django.http import HttpResponse # Importa a classe HttpResponse do módulo django.http, que é usada para criar respostas HTTP simples.
from django.urls import path # Importa a função path do módulo django.urls, que é usada para definir as rotas de URL do projeto.

def home(request): # Essa é a url raiz do projeto, 
    # que retorna uma resposta simples "Hello, World!" quando acessada
    return HttpResponse("Hello, World! a copa do mundo chegou.") # A função home recebe um objeto request como argumento e retorna uma resposta HTTP com o conteúdo "Hello, World!".
urlpatterns = [
    path('admin/', admin.site.urls), # O path recebe a URL 'admin/' 
    # e chama a função admin.site.urls,essa função é a rota (caminho/URL) para a interface de administração do Django, que é acessada através da URL 'admin/'.
    path('', home), # O path recebe a URL raiz e chama 
    # a função home definida acima , esse é o view, ou seja a função que será executada quando a URL raiz for acessada, e o nome da rota é 'home'.
]   # se eu quiser deixar na raiz do meu site , na pagina inicial eu preciso deixar 
    # Agora se eu quiser deixar em outra rota, por exemplo 'home/' eu preciso deixar path('home/', home) e acessar a url 'http://localhost:8000/home/' para ver a resposta "Hello, World!"
