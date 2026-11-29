# Episodio 1: tu primera base de datos

| Archivo | Qué hace |
| --- | --- |
| `primera_base.py` | Crea `tiendas.db` con la tabla `tiendas`, guarda la tienda Centro y la lee |
| `boss_archivo_olvidadizo.py` | Boss: guarda Polanco, cierra la base y la vuelve a abrir. Con `commit()` Polanco sigue ahí; bórrale esa línea y verás cómo se pierde |
| `mision.py` | Misión resuelta: `mis_juegos.db` con la tabla `videojuegos` y 3 juegos |

Corre `primera_base.py` primero (crea la tabla) y luego el Boss, desde esta carpeta. No hay que instalar nada:
`sqlite3` ya viene con Python.

```text
> python primera_base.py
[(1, 'Centro', 'CDMX', 820000)]
> python boss_archivo_olvidadizo.py
[(1, 'Centro', 'CDMX', 820000), (2, 'Polanco', 'CDMX', 690000)]
```

## Lo básico

```python
conexion = sqlite3.connect("tiendas.db")   # abre la base (si no existe, la crea)
cursor = conexion.cursor()                  # el "mensajero" que lleva las órdenes SQL
cursor.execute("CREATE TABLE ...")          # una orden en SQL
conexion.commit()                           # guarda los cambios (¡como guardar la partida!)
cursor.execute("SELECT * FROM tiendas")     # trae todas las filas…
print(cursor.fetchall())                    # …como una lista de tuplas
conexion.close()                            # cierra la base
```

- `INTEGER` es número entero y `TEXT` es texto.
- `id INTEGER PRIMARY KEY`: el número único de cada fila. No lo escribes tú: la base lo pone sola (1, 2, 3…).
- En SQL los textos van entre comillas simples: `'Centro'`.
- Las palabras de SQL van en MAYÚSCULAS: no es obligatorio, pero así no las confundes con Python.

## Errores comunes

| Error | Solución |
| --- | --- |
| El Centro sale dos o más veces (con otro id) | Corriste `primera_base.py` varias veces y cada vez se guarda otra vez. Borra `tiendas.db` y córrelo una sola vez (en el Episodio 3 aprendes a borrar filas con `DELETE`) |
| `sqlite3.OperationalError: no such table: tiendas` | Corre primero `primera_base.py`, que crea la tabla, y desde la misma carpeta |
| Guardaste algo y al volver a abrir la base no está | Te faltó `conexion.commit()` antes de `conexion.close()` |
| `sqlite3.OperationalError: near "...": syntax error` | Revisa el SQL: las comas entre columnas y las comillas simples de los textos |
| `table tiendas has no column named ...` | La tabla ya existía con otras columnas: borra `tiendas.db` y vuelve a correr el script |
