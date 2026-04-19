# Universidad Sergio Arboleda

## Segundo parcial teórico - Lenguajes de programación

Nombre: **Ingrese su nombre aqui**

## Instrucciones del parcial

Los ejercicios de selección múltiple se responden seleccionando la respuesta que considere más conviente. Para seleccionar una respuesta basta con escribir una `X` dentro de los corchetes que marcan la opción. Observe el siguiente ejemplo donde se ha seleccionado la opción 4.

```markdown
- [ ] Opción 1.
- [ ] Opción 2.
- [ ] Opción 3.
- [X] Opción 4.
```

## Pregunta 1

¿Qué comando se usa para crear un nuevo proyecto en Django?

- [ ] `python manage.py startproject`
- [ ] `django-admin startproject`
- [ ] `pip install startproject`
- [ ] `django startapp`

## Pregunta 2

¿En qué archivo se deben registrar las apps instaladas en Django?

- [ ] `urls.py`
- [ ] `models.py`
- [ ] `settings.py`
- [ ] `views.py`

## Pregunta 3

¿Qué función de Django se usa para redirigir al usuario después de un POST?

- [ ] `render()`
- [ ] `get_object_or_404()`
- [ ] `redirect()`
- [ ] `HttpResponse()`


## Pregunta 4

¿Cuál es el orden correcto para aplicar migraciones a las bases de datos en Django?

- [ ] `migrate` → `makemigrations`
- [ ] `startapp` → `migrate`
- [ ] `makemigrations` → `migrate`
- [ ] `runserver` → `makemigrations`

## Pregunta 5

¿Qué comando inicia el servidor de desarrollo de Django?

- [ ] `python manage.py startserver`
- [ ] `django-admin runserver`
- [ ] `python manage.py runserver`
- [ ] `pip run server`

## Pregunta 6

¿Qué comando se usa para crear una nueva app llamada todo dentro de un proyecto Django?

- [ ] `django-admin startapp todo`
- [ ] `pip install todo`
- [ ] `python manage.py startproject todo`
- [ ] `python manage.py startapp todo`

## Pregunta 7

Supón que tienes una app llamada `todo` en tu proyecto django llamado `todo_project`. ¿Qué función se usa en `todo_project/urls.py` para conectar las URLs de la app `todo` al proyecto principal?

- [ ] `path('', views.todo_list)`
- [ ] `include('todo.urls')`
- [ ] `redirect('todo.urls')`
- [ ] `import('todo.urls')`

## Pregunta 8

¿Cuál de las siguientes es la sintaxis correcta de **Jinja/Django** Templates para iterar sobre una lista de tareas?**

- [ ] `<for todo in todos> ... </for>`
- [ ] `{% for todo in todos %} ... {% endfor %}`
- [ ] `{{ for todo in todos }} ... {{ endfor }}`
- [ ] `# for todo in todos`

## Pregunta 9

En los templates de Django, ¿qué instrucción se usa para cargar archivos estáticos como CSS?

- [ ] `{% include static %}`
- [ ] `{{ load static }}`
- [ ] `{% load static %}`
- [ ] `{% static load %}`

## Pregunta 10

¿Cuál es el paso correcto para definir un modelo en Django que almacene tareas con un título?

- [ ] Crear una clase que herede de `django.db.models.Model` y definir un campo `CharField` para el título
- [ ] Escribir una función en `views.py` que retorne un diccionario con el título
- [ ] Agregar una entrada en `settings.py` con el nombre del modelo
- [ ] Crear un archivo `models.html` y definir el campo con etiquetas HTML

---

```python
print('¡Mucha suerte!')
```
