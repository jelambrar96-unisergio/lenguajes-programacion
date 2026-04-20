# Universidad Sergio Arboleda

## Segundo parcial teórico - Lenguajes de programación

Nombre: **Ingrese su nombre aqui**

## Instrucciones del parcial y Rúbrica de Requerimientos – Aplicación de Gestión de Tareas (Django)

## 1. Requerimientos Funcionales

### 1.1 Creación de tareas

La aplicación debe permitir a los usuarios crear tareas con los siguientes campos:

- [ ] **Nombre de la tarea** (obligatorio)
- [ ] **Fecha de creación**
    - [ ] Generada automáticamente al momento de crear la tarea
- [ ] **Descripción** (opcional)
- [ ] **Fecha límite** (obligatorio)
- [ ] **Prioridad**
    - [ ] Opciones: Baja, Media, Alta

### 1.2 Visualización de tareas

- [ ] Mostrar una lista de todas las tareas disponibles
- [ ] Permitir filtrado por:
    - [ ] Prioridad
    - [ ] Estado (opcional si se implementa)
- [ ] Mostrar información clave en la lista:
    - [ ] Nombre
    - [ ] Fecha límite
    - [ ] Prioridad

### 1.3 Edición de tareas

- [ ] Permitir modificar:
    - [ ] Nombre
    - [ ] Descripción
    - [ ] Fecha límite
    - [ ] Prioridad

- [ ] No permitir modificar:
    - [ ] Fecha de creación

### 1.4 Eliminación de tareas

- [ ] Permitir eliminar tareas
- [ ] Confirmación previa antes de eliminar

---

## 2. BONUS OPCIONAL - Requerimientos de Usuarios y Autenticación

- [ ] Sistema de autenticación (login/logout)
- [ ] Solo usuarios autenticados pueden:

    - [ ] Crear tareas
    - [ ] Editar tareas
    - [ ] Eliminar tareas
    - [ ] Asignar tareas a otros usuarios

---

## 3. Requerimientos de Interfaz (Frontend)

### 3.1 Templates HTML

- [ ] Uso de sistema de templates de Django
- [ ] Implementar **herencia de plantillas**:
    - [ ] `base.html` (estructura común)
    - [ ] Plantillas específicas:
- [ ] lista de tareas
- [ ] formulario de creación/edición
- [ ] confirmación de eliminación


### 3.2 Archivos estáticos

- [ ] Uso de archivos estáticos:
    - [ ] CSS → estilos visuales
    - [ ] JavaScript → interacción (validaciones, confirmaciones, etc.)
    - [ ] Es posible llamar a librerías externas como **react** o **boostrap**

### 3.3 Usabilidad

- [ ] Interfaz clara y responsive (adaptable a diferentes tamaños de pantallas)
- [ ] Navegación intuitiva
- [ ] Feedback visual (mensajes de éxito/error)

---

## 4. Requerimientos del Modelo de Datos (Django ORM)

Modelo principal: `Task`

Campos sugeridos:

```python
class Task(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    description = models.TextField(blank=True, null=True)
    # created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_tasks')
    # assigned_to = models.ForeignKey(User, on_delete=models.#CASCADE, related_name='assigned_tasks')
    due_date = models.DateField()
    priority = models.CharField(max_length=10, choices=[
        ('low', 'Baja'),
        ('medium', 'Media'),
        ('high', 'Alta')
    ])
```

Los campos como comentarios son opcionales. 

---

## 5. Requerimientos de Vistas (Views)

- [ ] Vista de lista de tareas (`ListView`)
- [ ] Vista de creación (`CreateView`)
- [ ] Vista de edición (`UpdateView`)
- [ ] Vista de eliminación (`DeleteView`)
- [ ] Uso de formularios basados en modelos (`ModelForm`)

---

## 6.  BONUS OPCIONAL – Vista de Calendario 📅

### 6.1 Funcionalidad

- [ ] Mostrar un calendario mensual
- [ ] Visualizar tareas según su **fecha límite**

### 6.2 Requerimientos técnicos

- [ ] Puede implementarse con:
    - [ ] JavaScript (ej. FullCalendar)
    - [ ] O lógica en Django + template

### 6.3 Características

- [ ] Resaltar días con tareas
- [ ] Mostrar lista de tareas al seleccionar una fecha

---

## 7. Requerimientos Técnicos Generales

- [ ] Uso del framework Django (MTV)
- [ ] Uso de buenas prácticas:
    - [ ] Separación de lógica (views, models, templates)
    - [ ] Código limpio y documentado
    - [ ] Manejo de errores básico
- [ ] Uso de migraciones para base de datos

---

## 8. Criterios de Evaluación (Rúbrica)

| Criterio                         | Deficiente (1-2) | Aceptable (3) | Bueno (4)                   | Excelente (5)              |
| ---------------------------------| ---------------- | ------------- | --------------------------- | -------------------------- |
| Funcionalidad CRUD   (20 puntos) | Incompleta       | Parcial       | Funciona con mínimos fallos | Completa y sin errores     |
| Modelo de datos      (20 puntos) | Incorrecto       | Mejorable     | Pequeños errores            | Bien estructurado          |
| Interfaz             (20 puntos) | Confusa          | Básica        | Clara                       | Atractiva y usable         |
| Uso de templates     (20 puntos) | Incorrecto       | Limitado      | Uso correcto                | Herencia bien implementada |
| Uso de estáticos     (20 puntos) | No usado         | Básico        | Correcto                    | CSS/JS bien integrados     |
| Bonus Autenticación  (20 puntos) | No implementada  | Básica        | Parcial                     | Completa                   |
| Bonus calendario     (20 puntos) | No implementado  | Básico        | Funciona parcialmente       | Completo y funcional       |


---

```python
print("Mucha Suerte!")
```
