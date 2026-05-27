<!-- markdownlint-disable MD033 -->

# Universidad Sergio Arboleda

## Examen Parcial 3 - Taller de Lenguajes de Programación

---

Fecha: Jueves 28 de Mayo de 2026

Nombre Completo: **Escriba su nombre aquí**

---

## Instrucciones del parcial

El siguiente parcial consta de dos partes: **cinco ejercicios de selección múltiple** con única respuesta y **cinco ejercicios prácticos** de SQL (cuatro obligatorios y uno bonus).

### Parte 1 — Selección múltiple

Los ejercicios de selección múltiple se responden seleccionando la respuesta que considere más conveniente. Para seleccionar una respuesta basta con escribir una `X` dentro de los corchetes que marcan la opción. Observe el siguiente ejemplo donde se ha seleccionado la opción 4.

```markdown
- [ ] Opción 1.
- [ ] Opción 2.
- [ ] Opción 3.
- [X] Opción 4.
```

### Parte 2 — Ejercicios prácticos de SQL

Los ejercicios prácticos consisten en escribir consultas SQL sobre la base de datos **Chinook** (`db.sqlite`), una tienda de música digital. El diagrama de tablas está disponible en `media/database-diagram.png`.

**Solo debe modificar los archivos dentro de la carpeta `queries/`.** No mueva, renombre ni elimine ningún otro archivo del parcial.

Para responder cada ejercicio, abra el archivo `.sql` correspondiente y escriba su consulta **después del comentario `-- TODO`**. Por ejemplo:

```sql
-- TODO: Escriba su consulta SQL aqui
SELECT FirstName FROM Customer;
```

Para verificar una respuesta ejecute el test correspondiente desde la carpeta raíz del parcial:

```bash
python -m unittest test/test_query01.py
```

Para ejecutar todos los tests a la vez:

```bash
python -m unittest discover -s test
```

Un resultado exitoso se ve así:

```
......
----------------------------------------------------------------------
Ran 6 tests in 0.012s

OK
```

---

<div style="page-break-after: always;"></div>

---

## Parte 1: Selección Múltiple — SQL (20 puntos)


---

### Pregunta 1 — Instrucción SELECT (4 puntos)

Dada la siguiente tabla `empleados`:

| id | nombre  | salario | departamento |
|----|---------|---------|--------------|
| 1  | Ana     | 3000    | Ventas       |
| 2  | Luis    | 4500    | TI           |
| 3  | María   | 3000    | Ventas       |
| 4  | Carlos  | 5000    | TI           |

¿Cuál de las siguientes consultas retorna **únicamente** los nombres y salarios de todos los empleados?

- [ ] a) `SELECT * FROM empleados;`
- [ ] b) `SELECT nombre, salario FROM empleados;`
- [ ] c) `SELECT nombre AND salario FROM empleados;`
- [ ] d) `SELECT (nombre, salario) FROM empleados;`

---

### Pregunta 2 — Cláusula WHERE (4 puntos)

Usando la misma tabla `empleados`, ¿cuál consulta retorna los empleados cuyo salario es **mayor a 3000** y pertenecen al departamento **'TI'**?

- [ ] a) `SELECT * FROM empleados WHERE salario > 3000 OR departamento = 'TI';`
- [ ] b) `SELECT * FROM empleados WHERE salario > 3000 AND departamento = 'TI';`
- [ ] c) `SELECT * FROM empleados WHERE salario > 3000, departamento = 'TI';`
- [ ] d) `SELECT * FROM empleados WHERE salario > 3000 HAVING departamento = 'TI';`

---

### Pregunta 3 — ORDER BY y LIMIT (4 puntos)

¿Cuál consulta retorna los **2 empleados con mayor salario**, ordenados de mayor a menor?

- [ ] a) `SELECT * FROM empleados ORDER BY salario LIMIT 2;`
- [ ] b) `SELECT * FROM empleados ORDER BY salario ASC LIMIT 2;`
- [ ] c) `SELECT * FROM empleados ORDER BY salario DESC LIMIT 2;`
- [ ] d) `SELECT * FROM empleados LIMIT 2 ORDER BY salario DESC;`

---

<div style="page-break-after: always;"></div>

### Pregunta 4 — GROUP BY (4 puntos)

¿Cuál consulta calcula el **salario promedio por departamento**?

- [ ] a) `SELECT departamento, AVG(salario) FROM empleados;`
- [ ] b) `SELECT departamento, AVG(salario) FROM empleados GROUP BY departamento;`
- [ ] c) `SELECT departamento, AVG(salario) FROM empleados ORDER BY departamento;`
- [ ] d) `SELECT departamento, AVG(salario) FROM empleados WHERE departamento GROUP BY salario;`

---

### Pregunta 5 — JOIN (4 puntos)

Se tienen dos tablas:

- `empleados(id, nombre, departamento_id)`
- `departamentos(id, nombre_depto, ciudad)`

¿Cuál consulta retorna el nombre del empleado junto con el nombre del departamento al que pertenece, incluyendo **solo** los empleados que tienen un departamento asignado?

- [ ] a) `SELECT e.nombre, d.nombre_depto FROM empleados e LEFT JOIN departamentos d ON e.departamento_id = d.id;`
- [ ] b) `SELECT e.nombre, d.nombre_depto FROM empleados e INNER JOIN departamentos d ON e.departamento_id = d.id;`
- [ ] c) `SELECT e.nombre, d.nombre_depto FROM empleados e, departamentos d;`
- [ ] d) `SELECT e.nombre, d.nombre_depto FROM empleados e FULL JOIN departamentos d ON e.departamento_id = d.id;`

---

<div style="page-break-after: always;"></div>

## Parte 2: Ejercicios Prácticos — SQL con Chinook (80 puntos)

La base de datos `db.sqlite` es una tienda de música digital llamada **Chinook**. A continuación se describen las tablas más relevantes:

| Tabla | Columnas principales |
|---|---|
| `Customer` | CustomerId, FirstName, LastName, Country, Email, SupportRepId |
| `Invoice` | InvoiceId, CustomerId, InvoiceDate, BillingCountry, Total |
| `InvoiceLine` | InvoiceLineId, InvoiceId, TrackId, UnitPrice, Quantity |
| `Track` | TrackId, Name, AlbumId, GenreId, Composer, Milliseconds, UnitPrice |
| `Album` | AlbumId, Title, ArtistId |
| `Artist` | ArtistId, Name |

---

### Ejercicio Práctico 1 — SELECT (20 puntos)

Obtén el **nombre** (`FirstName`), **apellido** (`LastName`) y **correo** (`Email`) de todos los clientes registrados en la tabla `Customer`.

Modifique el archivo: `queries/query-01.sql`

> **Pista:** Usa `SELECT` con las tres columnas sobre la tabla `Customer`.

```bash
python -m unittest test/test_query01.py
```

---

### Ejercicio Práctico 2 — WHERE (20 puntos)

Consulta todas las facturas de la tabla `Invoice` cuyo total supere los **$10 dólares**. Muestra el `InvoiceId`, `InvoiceDate`, `BillingCountry` y `Total`.

Modifique el archivo: `queries/query-02.sql`

> **Pista:** Filtra con `WHERE Total > 10`.

```bash
python -m unittest test/test_query02.py
```

---

<div style="page-break-after: always;"></div>

### Ejercicio Práctico 3 — ORDER BY y LIMIT (20 puntos)

Obtén las **10 pistas con mayor duración** de la tabla `Track`. Muestra el `Name` y los `Milliseconds` de cada pista, ordenando de mayor a menor duración.

Modifique el archivo: `queries/query-03.sql`

> **Pista:** Ordena por `Milliseconds DESC` y limita con `LIMIT 10`.

```bash
python -m unittest test/test_query03.py
```

---

### Ejercicio Práctico 4 — SUM (20 puntos)

Calcula la **suma total** de todos los campos `Total` de la tabla `Invoice`. El resultado debe ser una sola fila. Usa el alias `ingresos_totales` para el resultado.

Modifique el archivo: `queries/query-04.sql`

> **Pista:** Aplica `SUM(Total) AS ingresos_totales` sobre la tabla `Invoice`.

```bash
python -m unittest test/test_query04.py
```

---

### Ejercicio Bonus — JOIN (opcional, 20 puntos)

Muestra el **nombre de cada pista** (`t.Name AS pista`) junto con el **título del álbum** al que pertenece (`a.Title AS album`), uniendo las tablas `Track` y `Album` mediante `AlbumId`. Ordena el resultado por título de álbum.

Modifique el archivo: `queries/query-bonus.sql`

> **Pista:** Une `Track t` con `Album a` mediante `INNER JOIN` usando `t.AlbumId = a.AlbumId`.

```bash
python -m unittest test/test_query_bonus.py
```

----

Fin del examen
