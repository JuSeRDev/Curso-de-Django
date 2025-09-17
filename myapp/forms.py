from pydoc import text
from typing import Required
from django import forms
from django.forms import widgets

class Create_new_task(forms.Form):
  title = forms.CharField(label="Titulo de tarea", max_length=200, widget=forms.TextInput(attrs={'class': 'input'}))
  description = forms.CharField(label="Descripcion de tarea", widget=forms.Textarea(attrs={'class': 'input'}))
  
class Create_new_project(forms.Form):
  name = forms.CharField(label="Nombre del proyecto", max_length=200, widget=forms.TextInput(attrs={'class': 'input'}))

""" 

  # importamos forms de django
  # creamos la clase Create_new_task 

  # class Create_new_task(forms.Form):
  #   title = forms.CharField(label="Titulo de tarea", max_length=200)
  #   description = forms.CharField(label="Descripcion de tarea", widget=forms.Textarea)
  
  # heradamos forms.Form
  #? este es un tema que debo investigar mas a fondo

  # en myapp/views.py creamos un parametro a la funcion create_task
  # def create_task(request):
  #   return render(request, "create_task.html", {
  #     "form": Create_new_task()
  #   }) 
  
  -> vamos a create_task.html

  <- vengo de create_project.html

  # cremos la clase Create_new_project
  # class Create_new_project(forms.Form):
  #   name = forms.CharField(label="Nombre del proyecto", max_length=200)

-> vamos a views.py
"""