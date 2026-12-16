# Episodio 4: Gráfica, mapa y buscador (final de la temporada)

| Archivo | Qué hace |
| --- | --- |
| `app.py` | El Centro de Mando completo: el ranking, la página de cada tienda, registrar ventas, `/grafica`, `/mapa` y `/buscar` |
| `templates/grafica.html` | La página de la gráfica: enseña la imagen `static/grafica.png` |
| `templates/buscar.html` | El buscador por ciudad: un formulario GET y la tabla con lo que encontró |
| `boss_hacker_del_formulario.py` | El Boss final: el buscador arma el SQL con f-string |
| `mision.py` + `templates/mision_inicio.html` | Misión resuelta: el botón "Descargar Excel" (`/excel`) con el reporte de la T6E4 |
| `static/estilo.css` | Los colores PyHero, con el menú de arriba |
| `pyhero.db` | La base de las Tiendas PyHero |

## Cómo se corre

Necesitas lo de la Temporada 6: `pip install flask matplotlib folium pandas openpyxl`.

```bash
python app.py
```

Y abres **http://127.0.0.1:5000**. Arriba está el menú: Ranking, Registrar venta, Gráfica, Mapa y Buscar.

## La gráfica: `matplotlib.use("Agg")`

La gráfica es la misma de la T6E3, pero se guarda en `static/grafica.png` para que la página la enseñe con
`<img src="/static/grafica.png">`. Ojo con esta línea, que va ANTES de `import matplotlib.pyplot`:

```python
matplotlib.use("Agg")  # sin ventanas: en un servidor la gráfica solo se guarda como imagen
```

Sin ella, Matplotlib intenta usar ventanas, y Flask atiende cada página en otro hilo. En nuestra PC, sin esa línea
pedimos la gráfica 5 veces:

```text
…\app.py:64: UserWarning: Starting a Matplotlib GUI outside of the main thread will likely fail.
  plt.figure(figsize=(9, 5))
127.0.0.1 - - [16/Dec/2026 11:38:32] "GET /grafica HTTP/1.1" 200 -
…\app.py:64: UserWarning: Starting a Matplotlib GUI outside of the main thread will likely fail.
  plt.figure(figsize=(9, 5))
Exception ignored in: <function Image.__del__ at 0x000001EDF763F4C0>
Traceback (most recent call last):
  File "…\AppData\Local\Programs\Python\Python312\Lib\tkinter\__init__.py", line 4117, in __del__
    self.tk.call('image', 'delete', self.name)
RuntimeError: main thread is not in main loop
```

Cada vez sale el aviso, y **la tercera página se quedó trabada**: nunca contestó (las siguientes sí). Un servidor
que a veces se traba es peor que uno que truena: no sabes cuándo va a fallar.

## El mapa

El mapa de Folium de la T6E3, pero en vez de guardarlo en un archivo, la ruta regresa su HTML:

```python
return mapa.get_root().render()  # el HTML completo del mapa
```

Los mosaicos son de © OpenStreetMap contributors.

## El buscador: `request.args`

Un formulario sin `method="post"` manda lo que escribiste **en la dirección**, después del `?`:
`/buscar?ciudad=León`. En Flask se lee con `request.args.get("ciudad", "")` (si no viene, queda vacío).
Ojo: en la base la capital se llama "Ciudad de México", no "CDMX" (con "CDMX" salen 0 tiendas).

## 👾 El Boss final: el Hacker del Formulario

En `boss_hacker_del_formulario.py` el buscador arma el SQL **pegando el texto** con una f-string:

```python
cursor.execute(f"SELECT nombre, ciudad, ventas FROM sucursales WHERE ciudad = '{ciudad}'")
```

Alguien escribe en el buscador: `' OR '1'='1`. El SQL queda así:

```sql
SELECT nombre, ciudad, ventas FROM sucursales WHERE ciudad = '' OR '1'='1'
```

`'1'='1'` siempre es cierto… y la página le enseña **las 10 tiendas** (en nuestra PC: "10 tienda(s)"). Eso se
llama **inyección SQL**: lo que escribe el usuario se vuelve parte del SQL. Con el mismo truco, en un `UPDATE` o
un `DELETE`, podría cambiar o borrar datos de todas las tiendas.

El arreglo (en `app.py`) son los `?` de siempre: SQLite trata lo que escribió como **un texto**, nunca como SQL.

```python
cursor.execute("SELECT nombre, ciudad, ventas FROM sucursales WHERE ciudad = ?", (ciudad,))
```

Con `app.py`, el mismo `' OR '1'='1` da **0 tiendas**: no hay ninguna ciudad que se llame así.

> Regla de oro: **nunca** armes SQL con f-strings ni con `+`. Siempre `?`.

## Errores reales que te puedes encontrar

| Lo que ves | Por qué | El arreglo |
| --- | --- | --- |
| `RuntimeError: main thread is not in main loop` y una página que nunca carga | Matplotlib intenta abrir ventanas desde el servidor | `matplotlib.use("Agg")` antes de `import matplotlib.pyplot` |
| `ModuleNotFoundError: No module named 'folium'` (o `matplotlib`, `pandas`) | Falta instalar lo de la T6 | `pip install flask matplotlib folium pandas openpyxl` |
| La gráfica no cambia después de registrar una venta | El navegador guarda la imagen vieja (caché) | Recarga con Ctrl + F5 |

## Misión resuelta

`mision.py` agrega `/excel`: arma el `ventas.xlsx` de la T6E4 (hojas "Ranking" y "Por ciudad") y lo regresa con
`send_file`. Con `as_attachment=True` el navegador lo **descarga** en vez de intentar abrirlo:

```python
return send_file("reporte/ventas.xlsx", as_attachment=True)  # as_attachment: se descarga, no se abre
```

En nuestra PC: `GET /excel 200` y el archivo `ventas.xlsx` con las 10 tiendas en "Ranking" y las 9 ciudades en
"Por ciudad" (las dos de la Ciudad de México suman $1,510,000).

## ¡Temporada 10 completa!

Tu Centro de Mando ya vive en el navegador: ranking con estilo, una página por tienda, registrar ventas, gráfica,
mapa, buscador seguro y descarga de Excel. Lo que sigue: **Temporada 11, Automatiza tu oficina**.
