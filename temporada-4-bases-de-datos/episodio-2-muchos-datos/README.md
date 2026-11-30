# Episodio 2: guardar y leer muchos datos

| Archivo | Qué hace |
| --- | --- |
| `tiendas.db` | La base tal como queda al final del Episodio 1 (Centro y Polanco), para que empieces igual que en el video |
| `guardar_muchas.py` | Mete las 8 tiendas que faltan de un jalón con `executemany` |
| `leer_tiendas.py` | Lee todas las tiendas con un `for` e imprime `Tienda: ventas pesos` |
| `boss_comilla_traicionera.py` | Boss: guarda la tienda D'Leon con huecos (`?`). Trae comentado el `INSERT` con f-string: descoméntalo (y comenta el bueno) para ver el error |
| `mision.py` | Misión resuelta: `mis_juegos.db` con 5 juegos guardados con `executemany` |

Córrelos en este orden, desde esta carpeta, y **una sola vez** cada uno (cada corrida vuelve a guardar las tiendas):

```text
> python guardar_muchas.py
8 tiendas nuevas
> python leer_tiendas.py
Centro: 820000 pesos
Polanco: 690000 pesos
Guadalajara: 540000 pesos
...
Cancún: 370000 pesos
> python boss_comilla_traicionera.py
¡Tienda guardada!
> python leer_tiendas.py
...
D'Leon: 210000 pesos
```

## Lo básico

```python
nuevas = [                                   # una lista de tuplas: una tupla por fila
    ("Guadalajara", "Guadalajara", 540000),
    ("Monterrey", "Monterrey", 610000),
]
cursor.executemany("INSERT INTO tiendas (nombre, ciudad, ventas) VALUES (?, ?, ?)", nuevas)
conexion.commit()
print(cursor.rowcount, "tiendas nuevas")    # cuántas filas se guardaron

cursor.execute("SELECT * FROM tiendas")
for fila in cursor.fetchall():               # cada fila es una tupla: (id, nombre, ciudad, ventas)
    print(f"{fila[1]}: {fila[3]} pesos")     # fila[1] = nombre, fila[3] = ventas
```

- Una **tupla** es como una lista, pero con paréntesis y no se puede cambiar: `(1, 'Centro', 'CDMX', 820000)`.
- Los `?` son **huecos**: Python los llena en orden con los datos de la tupla y pone las comillas por ti.
- `execute` guarda una fila; `executemany` corre el mismo `INSERT` una vez por cada tupla de la lista.

## 🛡️ La regla de oro: los datos nunca van pegados en el SQL

```python
# MAL: si el nombre trae una comilla (D'Leon), el SQL se rompe
cursor.execute(f"INSERT INTO tiendas (nombre, ciudad, ventas) VALUES ('{nombre}', '{ciudad}', {ventas})")

# BIEN: huecos (?) y los datos aparte, en una tupla
cursor.execute("INSERT INTO tiendas (nombre, ciudad, ventas) VALUES (?, ?, ?)", (nombre, ciudad, ventas))
```

Con el f-string sale `sqlite3.OperationalError: near "Leon": syntax error`: la comilla de D'Leon cierra el texto
antes de tiempo. Además, pegar datos en el SQL deja que alguien cuele órdenes de SQL escondidas en un nombre
(eso se llama *inyección SQL*). Con huecos, eso no pasa.

## Errores comunes

| Error | Solución |
| --- | --- |
| Las tiendas salen repetidas (con otro id) | Corriste `guardar_muchas.py` (o el Boss) más de una vez. Vuelve a bajar `tiendas.db` del repo y corre cada script una sola vez |
| `sqlite3.OperationalError: no such table: tiendas` | Corre los scripts desde esta carpeta, donde está `tiendas.db` |
| `sqlite3.OperationalError: near "Leon": syntax error` | Armaste el `INSERT` con un f-string: usa huecos `?` y pasa los datos en una tupla |
| `sqlite3.ProgrammingError: Incorrect number of bindings supplied` | No coinciden los `?` con los datos: si hay 3 huecos, cada tupla lleva 3 valores |
| `IndexError: tuple index out of range` | Pediste una posición que no existe: las posiciones empiezan en 0 (`fila[0]` es el id, `fila[3]` las ventas) |
| `rowcount` sale `-1` | `rowcount` cuenta filas después de un `INSERT`, `UPDATE` o `DELETE`; con `SELECT` siempre da -1 |
