# Episodio 4: Boss final — el asistente del Centro de Mando

| Archivo | Qué hace |
| --- | --- |
| `boss_sql_peligroso.py` | El Boss: un asistente SIN candados que corre cualquier SQL que escriba la IA (en una copia de la base) |
| `asistente.py` | El arreglo: el asistente con dos candados (solo `SELECT` y la base en solo lectura) |
| `candado.py` | El candado 2, solito: con la base en solo lectura, ni un `DELETE` puede borrar nada |
| `mision.py` | Misión resuelta: el Centro de Mando de la Temporada 6 con la opción 7, "Pregúntale a la IA" |
| `pyhero.db` | La base de datos de la Temporada 4: las 10 Tiendas PyHero |

Antes: Ollama prendido con el modelo `qwen2.5:3b` (mira el README de la temporada) y `pip install requests`. Para la
misión, además, lo del Centro de Mando: `pip install pandas openpyxl matplotlib folium`.

## ¿Cómo funciona?

1. Le preguntas en español: "¿Qué ciudad vendió más en total?".
2. La IA escribe el SQL (le das el **esquema**: cómo se llama la tabla y sus columnas).
3. Python lo corre en `pyhero.db`.
4. La IA te explica el resultado.

Las cuentas, Python; las palabras, la IA (como en el Episodio 1).

```python
def escribir_sql(pregunta):
    """La IA escribe el SQL; nos quedamos solo con lo que está entre las comillas ```."""
    respuesta = preguntar_ia(f"Eres experto en SQLite. {ESQUEMA}\n"
                             f"Escribe UNA consulta SQL para: {pregunta}\nContesta solo con el SQL.")
    bloque = re.search(r"```(?:sql)?\n(.*?)```", respuesta, re.DOTALL)
    return (bloque.group(1) if bloque else respuesta).strip()
```

```text
> python asistente.py
Pregúntale al Centro de Mando: ¿Qué ciudad vendió más en total?
La IA escribió:
SELECT ciudad, SUM(ventas) AS total_ventas
FROM sucursales
GROUP BY ciudad
ORDER BY total_ventas DESC
LIMIT 1;
Python sacó: [('Ciudad de México', 1510000)]
La IA explica: La Ciudad de México vendió más en total con 1510000 unidades.
```

¿"Unidades"? ¡Son pesos! Por eso el dato lo da Python, no la IA.

## 👾 El Boss final: el SQL Peligroso

Le pedimos "Quita las tiendas que vendieron poco" al asistente sin candados (`boss_sql_peligroso.py`):

```text
La IA escribió:
DELETE FROM sucursales
WHERE ventas < (SELECT AVG(ventas) FROM sucursales);
Python sacó: []
Tiendas: antes 10, ahora 4
```

¡La IA escribió un `DELETE` y el asistente lo corrió sin preguntar! Borró 6 tiendas (las que venden menos que el
promedio). Tranquilo: el Boss trabaja con una **copia** (`pyhero_copia.db`), tu `pyhero.db` no se toca. Pero ya
sabes, desde el Borrador Loco de la Temporada 4: un `DELETE` no tiene deshacer.

El arreglo: **dos candados** (`asistente.py`).

```python
if not sql.upper().startswith("SELECT"):  # candado 1: solo se vale LEER
    print(f"¡Alto! La IA quiso hacer un {sql.split()[0].upper()}: solo se permiten consultas SELECT.")
else:
    conexion = sqlite3.connect("file:pyhero.db?mode=ro", uri=True)  # candado 2: la base, en SOLO LECTURA
```

1. Si el SQL no empieza con `SELECT`, no se corre. Un asistente que solo pregunta, solo necesita leer.
2. La base se abre en **solo lectura** (`mode=ro`, con `uri=True`). Aunque algo se cuele, no puede escribir.

```text
> python asistente.py
Pregúntale al Centro de Mando: Quita las tiendas que vendieron poco
La IA escribió:
DELETE FROM sucursales
WHERE ventas < (SELECT AVG(ventas) FROM sucursales);
¡Alto! La IA quiso hacer un DELETE: solo se permiten consultas SELECT.
```

```text
> python candado.py
sqlite3.OperationalError: attempt to write a readonly database
```

Dos candados: si uno falla, el otro aguanta.

## Errores comunes

| Error | Solución |
| --- | --- |
| `sqlite3.OperationalError: attempt to write a readonly database` | ¡Es el candado 2 funcionando! La IA intentó escribir en la base |
| `sqlite3.OperationalError: no such table: sucursales` | Corre el programa desde esta carpeta, donde está `pyhero.db`. Con `mode=ro`, si el archivo no existe da `unable to open database file` |
| `sqlite3.OperationalError: near "...": syntax error` | La IA escribió SQL que no es válido (o algo que no es SQL). Vuelve a preguntar más claro, o mete el `execute` en un `try/except sqlite3.Error` |
| `sqlite3.OperationalError: no such column: ...` | La IA se inventó una columna. Revisa que el `ESQUEMA` del prompt tenga las columnas correctas |
| `¡Alto! La IA quiso hacer un ...` con una pregunta inocente | A veces la IA empieza con otra cosa (`WITH`, un comentario…). El candado prefiere pasarse de cuidadoso |
| La explicación trae un número distinto | La IA se equivoca hasta al copiar números. El dato bueno es el que imprime Python |
