# Episodio 3: pregúntale a tu base

| Archivo | Qué hace |
| --- | --- |
| `tiendas.db` | La base tal como queda al final del Episodio 2 (las 11 tiendas, con D'Leon), para que empieces igual que en el video |
| `mis_juegos.db` | Tu base de videojuegos como queda después de la misión del Episodio 2 (5 juegos) |
| `preguntas.py` | Dos preguntas: las tiendas que venden más de medio millón (`WHERE`) y el top 3 (`ORDER BY ... DESC LIMIT 3`) |
| `actualizar.py` | Le cambia las ventas a Cancún con `UPDATE ... SET ... WHERE` |
| `boss_borrador_loco.py` | Boss: saca una copia (`respaldo.db`) y borra solo a D'Leon. Trae comentado el `DELETE` sin `WHERE`: descoméntalo (y comenta el bueno) para ver cómo se lleva todas las tiendas |
| `restaurar.py` | Regresa la copia: `respaldo.db` → `tiendas.db` |
| `leer_tiendas.py` | El del Episodio 2: imprime todas las tiendas, para ver cómo va tu base |
| `mision.py` | Misión resuelta: más horas a tu favorito y tu top 3 de juegos |

Córrelos desde esta carpeta, en este orden:

```text
> python preguntas.py
[('Centro', 820000), ('Polanco', 690000), ('Guadalajara', 540000), ('Monterrey', 610000)]
Centro: 820000 pesos
Polanco: 690000 pesos
Monterrey: 610000 pesos
> python actualizar.py
Tiendas actualizadas: 1
> python boss_borrador_loco.py
Tiendas borradas: 1
> python leer_tiendas.py
Centro: 820000 pesos
...
Cancún: 450000 pesos
```

## Lo básico: CRUD

| Letra | Qué es | En SQL |
| --- | --- | --- |
| C | Crear | `INSERT INTO tiendas ... VALUES (?, ?, ?)` (Episodios 1 y 2) |
| R | Leer | `SELECT nombre, ventas FROM tiendas WHERE ventas > ?` |
| U | Actualizar | `UPDATE tiendas SET ventas = ? WHERE nombre = ?` |
| D | Borrar | `DELETE FROM tiendas WHERE nombre = ?` |

```python
cursor.execute("SELECT nombre, ventas FROM tiendas WHERE ventas > ?", (500000,))   # el colador
cursor.execute("SELECT nombre, ventas FROM tiendas ORDER BY ventas DESC LIMIT 3")   # el top 3
for nombre, ventas in cursor.fetchall():   # desempacas la tupla: ya no necesitas fila[1] ni fila[3]
    print(f"{nombre}: {ventas} pesos")
```

- `SELECT nombre, ventas` trae solo esas columnas (`SELECT *` las trae todas).
- `WHERE` es un colador: solo pasan las filas que cumplen la condición.
- `ORDER BY ventas DESC` ordena de mayor a menor (sin `DESC`, de menor a mayor).
- `LIMIT 3` se queda con las primeras 3.
- **Ojo con la coma:** una tupla de un solo dato lleva coma al final: `(500000,)`. `(500000)` es solo un número.

## 🧹 La regla: UPDATE y DELETE, siempre con WHERE

```python
cursor.execute("DELETE FROM tiendas")                                   # ¡MAL! borra TODAS las tiendas
cursor.execute("DELETE FROM tiendas WHERE nombre = ?", ("D'Leon",))     # BIEN: solo la que cerró
```

Sin `WHERE`, el `DELETE` se lleva la tabla entera (y el `UPDATE` les cambia el dato a todas las filas). No hay
Ctrl + Z: por eso, antes de borrar, saca una copia de tu base con `shutil.copy("tiendas.db", "respaldo.db")`.

## Errores comunes

| Error | Solución |
| --- | --- |
| `sqlite3.ProgrammingError: parameters are of unsupported type` | A la tupla de un solo dato le falta la coma: `(500000,)`, no `(500000)` |
| `Tiendas borradas: 0` o `Tiendas actualizadas: 0` | Ninguna fila cumplió el `WHERE`: revisa el nombre tal cual está en la base (con acentos: `"Cancún"`) |
| Te quedaste sin tiendas | Corriste el `DELETE` sin `WHERE`: corre `restaurar.py` para regresar la copia. Si ya no sirve la copia, vuelve a bajar `tiendas.db` del repo |
| `restaurar.py` regresa la base vacía | Corriste el Boss sin `WHERE` dos veces, y la segunda copia ya estaba vacía. Vuelve a bajar `tiendas.db` del repo |
| `FileNotFoundError: ... 'respaldo.db'` | Todavía no hay copia: corre primero `boss_borrador_loco.py`, que la crea |
| `sqlite3.OperationalError: no such table: videojuegos` | `mis_juegos.db` no está en la carpeta: córrelo desde aquí o haz primero la misión del Episodio 2 |
