from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from .models import Project, Task
from django.shortcuts import get_object_or_404, render, redirect
from .forms import Create_new_project, Create_new_task
# Create your views here.

def hello(request):
  return HttpResponse("<h2>Hello World</h2>")

def about(request):
  # return HttpResponse("<h2>About</h2>")
  username = "Juanse"
  return render(request, "about.html", {
    "username": username
  })

def hello_params(request, username):
  return HttpResponse(f"<h2>Hello World {username}</h2>")

def hello_params_id(request, id):
  return HttpResponse(f"<h2>Hello World {id}</h2>")

def index(request):
  # return HttpResponse("<h2>Index pages</h2>")
  title = "Welcome to Django Course!!"
  return render(request, "index.html", {
    "title": title
    }) 
  # de esta forma renderizamos la plantilla index.html en la carpeta templates

# creamos una funcion neuva projects y task

def projects(request):
  # projects = list(Project.objects.values())
  projects = Project.objects.all()
  return render(request, "projects/projects.html", {
    "projects": projects
  })
  # return JsonResponse(projects, safe=False)

def tasks(request):
  tasks = Task.objects.all()
  return render(request, "tasks/tasks.html", {
    "tasks": tasks
  })
  # tasks = list(Task.objects.values())
  # return JsonResponse(tasks, safe=False)

def tasks_id(request, id):
  # tasks_id = Task.objects.get(id=id)
  tasks_id = get_object_or_404(Task, id=id)
  return HttpResponse(f"tasks: {tasks_id.title}")

def tasks_name(request, title):
  tasks_title = Task.objects.get(title=title)
  return render(request, "tasks/task.html") 
  # return HttpResponse(f"tasks: {tasks_title.title}")

# def create_task(request):
#   print(request.GET["title"])
#   print(request.GET["description"])
#   Task.objects.create(title=request.GET["title"], description=request.GET["description"], project_id=2)
#   return render(request, "create_task.html", {
#     "form": Create_new_task()
#   }) 

def create_task(request):
  if request.method == "GET":
    return render(request, "tasks/create_task.html", {
      "form": Create_new_task()
    })
  else:
    Task.objects.create(title=request.POST["title"], description=request.POST["description"], project_id=2)
    return redirect("tasks")

""" <- Llegamos de create_task.html """

def create_project(request):
  if request.method == "GET":
    return render(request, "projects/create_project.html", {
      "form": Create_new_project()
    })
  else:
    project = Project.objects.create(name=request.POST["name"])
    # print(project)
    # return render(request, "projects/create_project.html", {
    #   "form": Create_new_project()
    # })
    return redirect("projects")
    
def projects_detail(request, id):
  # project = Project.objects.get(id=id)
  # project = get_object_or_404(Project, id=id)
  project = Project.objects.get(id=id)
  tasks = Task.objects.filter(project_id=id)
  return render(request, "projects/detail.html", {
    "project": project,
    "tasks": tasks
  })


""" 
# creamos funciones como hello, about con return HttpResponse("<h2>Hello World</h2>") pro ejemplo
# para mostrar como funciona la ruta
# creamos una funcion nueva Hello_params
# que recibe un parametro username
# y devuelve la funcion Hello_params
# "Hello World juanse" en el htm l (viewport)

# creamos una funcion nueva Hello_params_id
# que recibe un parametro id
# y devuelve la funcion Hello_params_id
# "Hello World 1" en el html (viewport)

# creamos dos funciones nuevas

# def projects(request):
#   return HttpResponse("projects")

# def tasks(request):
#   return HttpResponse("tasks")

# tambien importamos Project y task --> from .models import Project, task
# tambien importamos JsonResonse --> from django.http import HttpResponse, JsonResponse
# para devolver datos en formato json

# dentro de la funcion projects y tasks usamos list()
# para convertir los objetos de la base de datos a una lista
# y devolverla en formato json

# projects = list(Project.objects.values())
# return JsonResponse(projects, safe=False)

# tasks = list(Task.objects.values())
# return JsonResponse(tasks, safe=False)

# de esta manera devolvemos en formato json los datos de la base de datos

# creamos una funcion nueva tasks_id
# que recibe un parametro id
# y devuelve la funcion tasks_id
# devuelve el titulo de la tarea con el id 1

# tambien importamos get_object_or_404 --> from django.shortcuts import get_object_or_404
# para devolver un error 404 si no se encuentra el objeto

# dentro de la funcion tasks_id usamos get_object_or_404()
# para devolver un error 404 si no se encuentra el objeto
# tasks_id = get_object_or_404(Task, id=id)

|------------------------------ render ------------------------------|

# ahora importamos render --> from django.shortcuts import get_object_or_404, render
# para renderizar una plantilla en este caso lo hicimos con la funcion index
# que renderiza la plantilla index.html
# hacemos que tengo:
# return render(request, "index.html")
# index.html esta dentro de la carpeta templates que creamos previamente
# tambien hicimos lo mismo para la funcion about
# que renderiza la plantilla about.html
# que esta dentro de la carpeta templates que creamos previamente
# y ponemos en def about --> return render(request, "about.html")
# ahora creamos lo mismo para la funcion projects y tasks
# que renderizan la plantilla projects.html y tasks.html
# que estan dentro de la carpeta templates

|------------------------------ templates ------------------------------|

# en la funcion def index agregamos una variable title que se pasara como plantilla en index.html
# def index(request):
#   # return HttpResponse("<h2>Index pages</h2>")
#   title = "Welcome to Django Course"
#   return render(request, "index.html", {
#     "title": title
#     }) 
# aqui pasamos la vaible como un tercer parametro a render que es un diccionario de {clave: "valor"}
# que se aplica en la plantilla index.html de la siguiente manera
# <h1>{{ title }}</h1>
# donde {{ title }} es la variable que se pasa como parametro a render
# y debe ser con doble llave {{ }}

# creamos una variable username que se pasara como plantilla en about.html
# def about(request):
#   username = "Juanse"
#   return render(request, "about.html", {
#     "username": username
#     })
# aqui pasamos la vaible como un tercer parametro a render que es un diccionario de {clave: "valor"}
# en el html creamos --> <p>Welcome created by {{ username }}</p>
# concatenando la variable username con el string "Welcome created by "

|------------------------------ Jinja loops ------------------------------|

# en la funcion projects creamos una variable projects que es una lista de proyectos
# projects = Project.objects.all()
# return render(request, "projects.html", {
#   "projects": projects
# })
# aqui pasamos como tercer parametro a render un diccionario de {"clave": "valor"}
# donde traemos toda la informacion guardad en la base de datos de projects
# y la pasamos como plantilla en projects.html
# esto devuelve un <QuerySet> en el projecs.html que colocamos un
# <p>{{ projects }}</p>

# ahora vamos a crear un bucle for en projects.html para mostrar el contenido de fomra organizada
# {% for project in projects %}
#   <p>{{ project.name }}</p>
# {% endfor %}

# {% for project in projects %} es como inicia el bucle que dice que por cada project en projects
# escriba project.name (el nombre del proyecto)
# {% endfor %} y asi es como termina el bucle

# hago lo mismo para la funcion tasks
# def tasks(request):
#   tasks = Task.objects.all()
#   return render(request, "tasks.html", {
#     "tasks": tasks
#   })

# en el html de tasks.html
<h1>Tasks</h1>
# {% for task in tasks %}
#   <div>
#     <h2>{{ task.title }}</h2>
#     <p>{{ task.description}}</p>
#     <p>Project: {{ task.project.name }}</p>
#     <p>Project id: {{ task.project.id }}</p>
#     <button>Eliminar</button>
#   </div>
# {% endfor %}

|------------------------------ Jinja loops ------------------------------|

# aqui pasamos para la plantilla tasks.html, alla esta la informacion
 -> vamos a tasks.html

 <- venimos de create_task.html

# Task.objects.create(title=request.GET["title"], description=request.GET["description"], project_id=2)
# creamos esta linea para crear una tarea nueva en la funcion create_task
# teniendo en cuenta que project_id es el id del proyecto y que lo estamos asignando en codigo, no es lo ideal
# lo ideal es que el usuario elija el proyecto
# no deberiamos usar un metodo GET si no post

-> vamos a create_task.html

<- volvemos de create_task.html para hacer una modificacion en la funcion create_task

# modificamos la funcion create_task
# def create_task(request):
#   if request.method == "GET":
#     return render(request, "create_task.html", {
#       "form": Create_new_task()
#     })
#   else:
#     Task.objects.create(title=request.POST["title"], description=request.POST["description"], project_id=2)
#     return redirect("/tasks/")

# de esta manera si enviamos el formulario se crea la tarea y se redirige a la pagina de tasks
# si no enviamos el formulario se renderiza la plantilla create_task.html

-> volvemos a create_task.html

<- llegamos de create_task.html

# creamos la funcion create_project
# def create_project(request):
#   return render(request, "projects/create_project.html")

-> vamos a urls.py
  
  modificamos la funcion deff create_project
  def create_project(request):
  return render(request, "projects/create_project.html", {
    "form": Create_new_project()
  })

<- venimos de create_project.html

# modificamos nuevame la funcion create_project
# def create_project(request):
#   if request.method == "GET":
#     return render(request, "projects/create_project.html", {
#       "form": Create_new_project()
#     })
#   else:
#     project = Project.objects.create(name=request.POST["name"])
#     print(project)
#     return render(request, "projects/create_project.html", {
#       "form": Create_new_project()
#     })
# de esta manera definimos la funcion create_project pra enviar la informacion al backend
# y guardarla en nuestra base de datos

<- vengo de urls.py

# modifique la funcion create_task porque ya le pusimos nomrbes a las direcciones
# def create_task(request):
#   if request.method == "GET":
#     return render(request, "tasks/create_task.html", {
#       "form": Create_new_task()
#     })
#   else:
#     Task.objects.create(title=request.POST["title"], description=request.POST["description"], project_id=2)
#     return redirect("tasks") -> este es el cambio que hicimos

#  return redirect("tasks") -> este es el cambio que hicimos
  

"""