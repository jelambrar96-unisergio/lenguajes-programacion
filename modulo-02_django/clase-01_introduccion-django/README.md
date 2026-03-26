# Clase 02-01: Introducción a Django

## 1. ¿Qué es Django?

Django es un **framework de desarrollo** web de alto nivel escrito en **Python** que permite crear aplicaciones web de manera rápida y segura. Sigue el patrón de diseño Modelo-Vista-Plantilla (Model-View-Template, MVT).  

![alt text](media/image-02-django-hello-world.png)

## 2. ¿Por qué usar Django?

**Django es un framework web que ahorra tiempo y hace que el desarrollo web sea una alegría.** Permite construir y mantener aplicaciones web de alta calidad con un mínimo de complicaciones.

Django es parte de una nueva generación de frameworks web que resuelven problemas fundamentales del desarrollo web tradicional. Mientras que en los primeros días los desarrolladores escribían cada página HTML manualmente (un proceso tedioso y propenso a errores), Django **proporciona una infraestructura de programación** que permite a los desarrolladores enfocarse en la lógica de negocio en lugar de reinventar la rueda constantemente.

### Ventajas de Django sobre otros Frameworks

#### **1. Separación de Responsabilidades**

Django implementa el patrón **MVT (Model-View-Template)**, que separa claramente:

- **Modelos**: Definición y acceso a datos
- **Vistas**: Lógica de negocio y enrutamiento de solicitudes
- **Templates**: Interfaz de usuario

Esta separación permite que **componentes sean débilmente acoplados**, lo que significa que cada pieza puede cambiar independientemente sin afectar las otras.

#### **2. Productividad**

- Reduce código repetitivo y boilerplate
- Permite a diseñadores trabajar en HTML/CSS sin tocar código Python
- Los programadores pueden trabajar en Python mientras los diseñadores trabajan en templates simultáneamente
- Incluye herramientas administrativas automáticas (admin interface)

#### **3. Seguridad**

A diferencia de PHP, que requiere que los desarrolladores aprendan sobre seguridad después de cometer errores, Django proporciona protecciones integradas contra vulnerabilidades comunes como:

- Inyección SQL
- Cross-Site Scripting (XSS)
- Cross-Site Request Forgery (CSRF)

#### **4. URLs Limpias ("Pretty URLs")**

Django fomenta URLs limpias y legibles como `/time/plus/3/` en lugar de `/time/plus?hours=3`. Esto es mejor para SEO, usabilidad y profesionalismo.

#### **5. Comunidad y Madurez**

Django nació de aplicaciones reales en producción (sitios de noticias del Lawrence Journal-World), no de ejercicios académicos. Esto significa que:

- Resuelve problemas reales que los desarrolladores enfrentan
- Es mejorado constantemente por desarrolladores que "comen su propio perro"
- Tiene una comunidad activa y amigable

## 3. ¿Cómo funciona Django?

### 3.1. El modelo Modelo-Vista-Template (MVT)

![alt text](media/image-03-mvt.png)
**Figura 2: Modelo Modelo-Vista-Template (MVT) de django**. Imagen toamda de [GeeksforGeeks](https://www.geeksforgeeks.org/python/django-project-mvt-structure/)

## 4. ¿Cómo instalar Django?

Para instalar Django, se recomienda utilizar **Python 3.11**. Sigue estos pasos para configurar tu entorno de desarrollo:

### 4.1. Crear el directorio del proyecto

Primero, abre una terminal y crea una carpeta para tu proyecto, luego accede a ella:

```bash
mkdir mi-proyecto-django
cd mi-proyecto-django
```

### 4.2. Crear un entorno virtual

Es una buena práctica aislar las librerías de cada proyecto. Utilizaremos el módulo `venv` de Python:

```bash
python -m venv env
```

> **Nota:** Aunque aquí usamos `venv`, también puedes gestionar entornos virtuales con otras herramientas potentes como **conda**, **uv** o **virtualenv**.

### 4.3. Activar el entorno e instalar Django

Activa el entorno virtual e instala la versión **5.1.2** de Django (versión estable actual):

```bash
# En Windows:
env\Scripts\activate
# En macOS/Linux:
source env/bin/activate

# Instalar Django
pip install django==5.1.2
```

### 4.4. Inicializar el proyecto

Crea la estructura inicial del proyecto Django en el directorio actual utilizando el punto (`.`) al final:

```bash
django-admin startproject nombre_del_proyecto .
```

## 5. ¿Cómo es la estructura de un proyecto Django?

Al ejecutar el comando anterior, Django crea una estructura de archivos organizada. Dentro de la carpeta del proyecto (donde se encuentra el archivo `manage.py`), verás una subcarpeta con el mismo nombre del proyecto que contiene:

```plain
.
├── manage.py
└── nombre_del_proyecto/
    ├── __init__.py
    ├── settings.py
    ├── urls.py
    ├── asgi.py
    └── wsgi.py
```

- **`__init__.py`**: Marks a directory as a Python package and can execute package-level initialization code.
- **`settings.py`**: Contains all configuration settings for the project, including installed apps, middleware, databases, templates, static files, and security options that define the project’s behavior and environment.
- **`urls.py`**: Defines the URL routing configuration for the project, mapping URL patterns to corresponding views or other URL files to direct incoming requests to the appropriate part of the application.
- **`asgi.py`**: Asynchronous Server Gateway Interface (ASGI) acts as the entry point for asynchronous web servers, enabling tasks like WebSockets and real-time updates through servers such as Daphne or Uvicorn.
- **`wsgi.py`**: Web Server Gateway Interface (WSGI) file helps Django application to communicate with a web server when deploying the project. It acts as a bridge between Django and the server.

## 6. ¿Cómo ejecutar el servidor de desarrollo?

Para ejecutar el servidor de desarrollo, utiliza el siguiente comando:

```bash
python manage.py runserver
```

## 7. ¿Cómo ejecutar el servidor en producción usando gunicorn?

Muchas veces se desea ejecutar el servidor en producción, para ello se puede utilizar gunicorn. **Gunicorn** es un servidor de aplicaciones web escrito en Python que se utiliza para ejecutar aplicaciones web escritas en Python.

Para **instalar Gunicorn**, utiliza el siguiente comando:

```bash
pip install gunicorn
```

Para **ejecutar el servidor en producción**, utiliza el siguiente comando:

```bash
gunicorn nombre_del_proyecto.wsgi:application --bind [IP_ADDRESS]
```

## Conclusión

Django es superior a otros frameworks porque combina **productividad, seguridad, y buenas prácticas de diseño** en una sola plataforma. Su implementación del patrón MVC no es solo teórica, sino práctica y orientada a resolver problemas reales del desarrollo web moderno.

## Bibliografía

- *The Definitive Guide to Django* - Adrian Holovaty and Jacob Kaplan-Moss.
![alt text](image.png)

## Otros recursos y material recomendado

Listas de reproducción de YouTube:

- [Píldoras informáticas - Curso Django](https://www.youtube.com/playlist?list=PLU8oAlHdN5BmfvwxFO7HdPciOCmmYneAB)
- [OpenBootcamp - Curso Django](https://www.youtube.com/playlist?list=PLkVpKYNT_U9cl3hhVg_ROOlSY33uuBWZh)
- [Informaticonfig - Curso Django desde cero](https://www.youtube.com/playlist?list=PLkVpKYNT_U9cl3hhVg_ROOlSY33uuBWZh)

---
