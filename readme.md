![logo django](https://static.djangoproject.com/img/logos/django-logo-negative.png)
### Django
## instruacciones paso a paso

1. instalamos vitualenv con el comando: **pip install virtualenv**
2. creamos una maquina virtual con el comando: **virtualenv venv**
3. activamos la maquina virtual con el comando: **source venv/bin/activate**
4. instalamos django con el comando: **pip install django**
5. creamos un proyecto con el comando: **django-admin startproject mysite**
6. ahora vamos a aprovechar el archivo "manage.py" para crear un servidor con el comando **python3 manage.py runserver**, tamien podemos crar un servidor con un puerto especifico por ejemplo **python3 manage.py runserver 3000**

con esta base ya podemos comenzar a trabajar en nuestro proyecto con django instalado, python funcionando correctamente, utilizando una maquina virtual y un servidor local en el puerto 3000 en este caso

----

## Proyecto: Gestión de Proyectos y Tareas (Django)

Este repositorio contiene una aplicación Django utilizada como práctica del curso. Implementa un CRUD básico para `Project` y `Task`, vistas con templates, formularios, rutas con nombre y archivos estáticos.

### Requisitos
- Python 3.10+ (recomendado)
- pip
- virtualenv

### Instalación y entorno
```bash
# 1) Crear y activar entorno virtual
pip install virtualenv
virtualenv venv
source venv/bin/activate

# 2) Instalar dependencias
pip install django

# 3) Migraciones
python3 manage.py makemigrations
python3 manage.py migrate

# 4) Usuario admin (opcional)
python3 manage.py createsuperuser
```

### Ejecutar el servidor
```bash
python3 manage.py runserver         # puerto 8000 por defecto
python3 manage.py runserver 3000    # puerto personalizado 3000
```

### Estructura del proyecto
```
Django/
├── db.sqlite3
├── manage.py
├── mysite/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── myapp/
    ├── admin.py
    ├── forms.py
    ├── models.py
    ├── urls.py
    ├── views.py
    ├── migrations/
    ├── templates/
    │   ├── layouts/base.html
    │   ├── index.html
    │   ├── projects/
    │   │   ├── projects.html
    │   │   └── detail.html
    │   └── tasks/
    └── static/
        └── style/main.css
```

### Rutas principales (con nombre)
- `/` → `index` (inicio)
- `/about/` → `about`
- `/projects/` → `projects` (lista)
- `/projects/<id>` → `projects_detail` (detalle con tareas)
- `/tasks/` → `tasks` (lista)
- `/create_project/` → `create_project`
- `/create_task/` → `create_task`

En templates usa `{% url 'nombre' %}` y en vistas `redirect('nombre')` para evitar romper enlaces si cambian los paths.

### Archivos estáticos
- Para usar CSS/imagenes, añade `{% load static %}` en la plantilla y referencia con `{% static 'style/main.css' %}`.
- En desarrollo (`DEBUG=True`), `django.contrib.staticfiles` sirve esos archivos automáticamente.
- En producción, configura `STATIC_ROOT` y ejecuta `python manage.py collectstatic`.

### Comandos útiles
```bash
python3 manage.py shell         # shell interactiva
python3 manage.py check         # verificación del proyecto
python3 manage.py sqlmigrate myapp 0001  # ver SQL de migración
```

### Documentación extendida
Consulta `tutorial.md` para una guía completa paso a paso, con explicaciones detalladas de:
- Imports y funciones por archivo
- Flujo request/response
- Formularios, validaciones y mejores prácticas
- Manejo de estáticos y despliegue

---

Autor: Juanse — Proyecto de práctica con Django
