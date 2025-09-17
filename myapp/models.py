from django.db import models

# Create your models here.

class Project(models.Model):
  name = models.CharField(max_length=100)

  def __str__(self):
    return self.name

class Task(models.Model):
  title = models.CharField(max_length=100)
  description = models.TextField(max_length=200)
  project = models.ForeignKey(Project, on_delete=models.CASCADE)
  done = models.BooleanField(default=False)

  def __str__(self):
    return f"{self.title} --> proyecto: {self.project.name}"

""" 
  # Para conectar el modelo con la base de datos
  # voy a ir a mysite/settings.py
  # y agregar 'myapp' a la lista de INSTALLED_APPS
  # de esta manera django sabe que tiene que usar el modelo
  # luego entro a terminal y ejecuto python3 manage.py makemigrations
  # y python3 manage.py migrate de estta manera se crean las tablas en la base de datos
  # luego entro a la base de datos y veo que se crearon las tablas
  # ahora creamos dos classes, Project y Task
  # Project tiene un campo name que es un string de maximo 100 caracteres
  # Task tiene un campo title que es un string de maximo 100 caracteres
  # Task tiene un campo description que es un string de maximo 200 caracteres
  # Task tiene un campo project que es una relacion con Project
  # la relacion es una ForeignKey que es una relacion de muchos a uno
  # es decir que una Task pertenece a un Project
  # --> project = models.ForeignKey(Project, on_delete=models.CASCADE)
  # on_delete=models.CASCADE significa que si se elimina un Project, se eliminan todas las Tasks que pertenecen a ese Project

  # creamos un metodo __str__ para que cuando se meustre el nombre
  # de la Task en el admin, se muestre el nombre de la Task
  # def __str__(self):
  #   return self.title
  # y en Project
  # def __str__(self):
  #   return self.name

  # creamos un campo done que es un booleano
  # done = models.BooleanField(default=False)
  # es un checkbox que por defecto es False

"""
