from django.urls import path
from . import views

urlpatterns = [
  path('', views.index, name="index"),
  path('hello/', views.hello, name="hello"),
  path("about/", views.about, name="about"),
  path('hello/<str:username>', views.hello_params, name="hello_params"),
  path('hello_id/<int:id>', views.hello_params_id, name="hello_params_id"),
  path('projects/', views.projects, name="projects"),
  path('projects/<int:id>', views.projects_detail, name="projects_detail"),
  path('tasks/', views.tasks, name="tasks"),
  path('tasks/<int:id>', views.tasks_id, name="tasks_id"),
  path('tasks/<str:title>', views.tasks_name, name="tasks_name"),
  path('create_task/', views.create_task, name="create_task"),
  path('create_project/', views.create_project, name="create_project"),
]

""" 
# cree esta carpeta para organizar mejor las urls que viene de myapp
# posteriormente vamos a unificar todas las urls que vienen de aqui para llevarlas a urls.py de mysite 
# 
# PARAMETROS DE LA URL
# creamos un path --> path('hello/<str:username>', views.Hello_params),
# donde <str:username> es un parametro de la url
# cuando se llama a la url se pasa el parametro username 
# por ejemplo http://127.0.0.1:3000/hello/juanse
# entonces el parametro username es juanse
# y en views.py se recibe el parametro username en una funcion nueva
#  def Hello_params(request, username):
#  return HttpResponse(f"<h2>Hello World {username}</h2>")
# de esta manera creamos una url nueva con un parametro username
# que devuelve la funcion Hello_params
# "Hello World juanse" en el html (viewport)
#
# cree un path nuevo --> path('hello_id/<int:id>', views.hello_params_id),
# donde <int:id> es un parametro de la url
# cuando se llama a la url se pasa el parametro id 
# por ejemplo http://127.0.0.1:3000/hello_id/1
# entonces el parametro id es 1
# y en views.py se recibe el parametro id en una funcion nueva
#  def Hello_params_id(request, id):
#  return HttpResponse(f"<h2>Hello World {id}</h2>")
# de esta manera creamos una url nueva con un parametro id
# que devuelve la funcion Hello_params_id
# "Hello World 1" en el html (viewport)

# creamos 2 paths nuevos
# path('projects/', views.projects),
# path('tasks/', views.tasks),

# creamos un path nuevo --> path('tasks/<int:id>', views.tasks_id),
# donde <int:id> es un parametro de la url
# cuando se llama a la url se pasa el parametro id 
# por ejemplo http://127.0.0.1:3000/tasks/1
# entonces el parametro id es 1
# y en views.py se recibe el parametro id en una funcion nueva
# def tasks_id(request, id):
#   tasks_id = Task.objects.get(id=id)
#   return HttpResponse(f"tasks: {id}")
# de esta manera creamos una url nueva con un parametro id
# que devuelve la funcion tasks_id
# "tasks: 1" en el html (viewport)

<- venimos de views.py

# creamos un path nuevo --> path('create_task/', views.create_task),

-> vamos a create_project.html

<- venimos de create_task.html

# ponemos a cada path un nombre como por ejemplo name="index" para identificarlo
# esto nos ayuda a identificar la url
# ahora vamos a views.py de myapp para hacer el llamado a la url por el nombre
# ahora cada vez que yo cambie el nombre de la ruta o url no importa porque no debo cambiarlo en el resto de documentos
# porque todo esta llamado por el nombre que funciona como si fuera un alias


-> vamos a views.py de myapp

"""