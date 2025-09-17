"""
URL configuration for mysite project.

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
from django.urls import path, include


urlpatterns = [
    path('admin/', admin.site.urls),
    path("", include("myapp.urls"))
]

""" 
    # aqui utilice include para unificar todas las urls que vienen de myapp
    # de esta manera organizo mas facil todas las urls y cargo menos el archivo principal
    # --> path("", include("myapp.urls"))
    # el string vacion path("", ) es para indicar que antes de las urls de myapp no va ningun nombre previo
    # por ejemplo "http://127.0.0.1:3000/about/"
    # si le coloco algo asi como path("home/", include("myapp.urls"))
    # entonces la url queda "http://127.0.0.1:3000/home/about/"

    # creamos un usuario y contraseña desde consola usando puthon3 manage.py createsuperuser, ten en cuenta que
    # debo estar en el entorno virutal --> source venv/bin/activate
    # luego ejecuto python3 manage.py createsuperuser
    # me pide que cree usuario, correo y contraseña
    # luego reactivo el servidor usando python manage.py runserver 3000 --> si quiero que sea en el puerto 3000
    # si solo quiero que lo abra en el puerto 8000 --> python manage.py runserve
    # aqui pasamos a la carpeta admin.py de myapp ./myapp/admin.py
"""