# Episodio 2: Registrar una venta

| Archivo | Qué hace |
| --- | --- |
| `centro_de_mando.py` | El código del video: el menú con el ranking y la opción 2, registrar una venta (con `try/except`) |
| `boss_usuario_travieso.py` | El Boss: sin `try/except`, si escribes "mil" el programa truena con `ValueError` |
| `mision.py` | Misión resuelta: no acepta ventas negativas ni de cero |
| `pyhero.db` | La base de datos del Boss de la Temporada 4: las 10 Tiendas PyHero |

Córrelo **desde esta carpeta** (la base tiene que estar junto al `.py`). Ojo: registrar una venta **sí cambia**
`pyhero.db`. Si quieres empezar de cero, cópiala otra vez del repo.

```text
> python centro_de_mando.py

=== CENTRO DE MANDO PYHERO ===
1. Ranking de tiendas
2. Registrar una venta
0. Salir
Elige una opción: 2
1. Tienda PyHero Centro
...
9. Tienda PyHero León
10. Tienda PyHero Cancún
¿Cuál tienda?: 9
¿Cuánto vendió?: 50000
¡Listo! Tienda PyHero León vendió $50,000 más
```

Y en el ranking, León pasa de $150,000 a $200,000 y sube del lugar 10 al 9.

## `int(input(...))`: texto a número

`input` siempre regresa texto, y el texto no se suma como número: `"150000" + "50000"` da `"15000050000"` (los
pega). `int` convierte el texto en un número entero:

```python
venta = int(input("¿Cuánto vendió?: "))
```

## Las listas cuentan desde 0

`fetchall()` regresa una lista de filas. La tienda 1 está en el lugar 0, la 2 en el 1… por eso `eleccion - 1`.
Y el `[0]` del final saca el primer valor de la fila (el nombre):

```python
nombre = tiendas[eleccion - 1][0]
```

## `UPDATE` con `?` y `commit()`

```python
cursor.execute("UPDATE sucursales SET ventas = ventas + ? WHERE nombre = ?", (venta, nombre))
conexion.commit()
```

Los `?` se llenan en orden con la tupla: el primero con `venta`, el segundo con `nombre`. Sin `commit()` el cambio
se pierde al cerrar la conexión.

## 👾 El Boss: el Usuario Travieso

Si alguien escribe `mil` (con letras) donde va un número, `int("mil")` no puede convertirlo:

```text
ValueError: invalid literal for int() with base 10: 'mil'
```

y se cierra todo el programa. El arreglo es `try/except`: **intenta** lo de adentro del `try`, y si truena con un
`ValueError`, en lugar de cerrarse hace lo del `except`:

```python
try:
    venta = int(input("¿Cuánto vendió?: "))
    ...
except ValueError:
    print("Eso no es un número")
```

## Errores comunes

| Error | Solución |
| --- | --- |
| `ValueError: invalid literal for int() with base 10: 'mil'` | Escribieron algo que no es un número. Pon el `int(input(...))` dentro de un `try` con su `except ValueError` |
| Escribes `1,000` y dice "Eso no es un número" | `int` no entiende la coma de los miles: escribe `1000` |
| `IndexError: list index out of range` | Elegiste una tienda que no existe (por ejemplo la 15): solo hay 10. Bonus: atrápalo con otro `except IndexError` |
| Registras la venta pero en el ranking no cambia | Te faltó `conexion.commit()`: sin él, el cambio no se guarda |
| La venta se le sumó a otra tienda | Revisa el `eleccion - 1`: la tienda 1 está en el lugar 0 de la lista |
| `sqlite3.OperationalError: no such table: sucursales` | No encontró la base: corre el programa desde esta carpeta (`cd`), donde está `pyhero.db` |
