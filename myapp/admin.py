from django.contrib import admin
from .models import Project, Task

# Register your models here.

admin.site.register(Project)
admin.site.register(Task)

"""
  # importamos desde models
  # from .models import Project, Task
  # luego agregamos las lineas
  # admin.site.register(Project)
  # admin.site.register(Task)
  # de esta manera se pueden ver los modelos en el admin
  # localhost --> http://127.0.0.1:3000/admin/

  # vamos a models.py donde tenemos las clases Project y Task
  # y agregamos el metodo __str__ para que cuando en vez de mostrar en admin
  # project object (1) o task object (1)
  # se muestre el nombre del project o task
  # def __str__(self):
  #  return self.name
  
"""