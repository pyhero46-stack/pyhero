# Episodio 3: Gráfica y mapa desde la base

| Archivo | Qué hace |
| --- | --- |
| `centro_de_mando.py` | El código del video: el menú con la opción 3 (gráfica de ventas) y la 4 (mapa de tiendas, que se abre solo en tu navegador) |
| `boss_archivos_perdidos.py` | El Boss: guarda todo en la carpeta `reporte/`, pero nadie la crea y truena con `FileNotFoundError` |
| `mision.py` | Misión resuelta: el popup del mapa también dice cuántos clientes tiene cada tienda |
| `pyhero.db` | La base de datos del Boss de la Temporada 4: las 10 Tiendas PyHero |

Necesitas Pandas, Matplotlib y Folium (`pip install pandas matplotlib folium`, o el `requirements.txt` del repo).
Córrelo **desde esta carpeta** (la base tiene que estar junto al `.py`). La gráfica y el mapa se guardan en la
carpeta `reporte/`, que el programa crea solito.

```text
> python centro_de_mando.py

=== CENTRO DE MANDO PYHERO ===
1. Ranking de tiendas
2. Registrar una venta
3. Gráfica de ventas
4. Mapa de tiendas
0. Salir
Elige una opción: 3
¡Gráfica lista! reporte/ventas.png
...
Elige una opción: 4
¡Mapa listo! reporte/mapa.html
```

Y el mapa se abre en tu navegador, con un marcador por tienda: verde si vendió 500,000 o más, naranja desde 250,000
y rojo abajo de eso.

## Una función para las dos opciones

La gráfica y el mapa necesitan lo mismo: la tabla de la base en un DataFrame. Por eso hay una sola función que la
lee (con `pd.read_sql`, como en la Temporada 4) y las dos la usan:

```python
def leer_tiendas():
    conexion = sqlite3.connect(BASE)
    tiendas = pd.read_sql("SELECT * FROM sucursales", conexion)
    conexion.close()
    return tiendas
```

## `webbrowser.open`: el mapa se abre solo

```python
webbrowser.open(os.path.abspath("reporte/mapa.html"))
```

`webbrowser` viene con Python (no se instala). `os.path.abspath` le da la ruta completa del archivo
(`C:\...\reporte\mapa.html`), para que el navegador lo encuentre.

## 👾 El Boss: los Archivos Perdidos

Todo lo que crea el Centro de Mando va a la carpeta `reporte/`, para que no se revuelva con tu código. Pero si la
carpeta no existe, Python no la inventa:

```text
FileNotFoundError: [Errno 2] No such file or directory: 'reporte/ventas.png'
```

El error es largo porque truena **adentro** de Matplotlib: lee siempre la **última línea**. El arreglo es crear la
carpeta antes de guardar:

```python
os.makedirs("reporte", exist_ok=True)  # si ya existe, no pasa nada
```

Sin `exist_ok=True`, la segunda vez truena, porque la carpeta ya existe:

```text
FileExistsError: [WinError 183] No se puede crear un archivo que ya existe: 'reporte'
```

## Errores comunes

| Error | Solución |
| --- | --- |
| `FileNotFoundError: [Errno 2] No such file or directory: 'reporte/ventas.png'` | La carpeta `reporte` no existe: pon `os.makedirs("reporte", exist_ok=True)` antes del `savefig` y del `save` |
| `FileExistsError: ... 'reporte'` | Le faltó `exist_ok=True` al `os.makedirs` |
| `ModuleNotFoundError: No module named 'folium'` (o `'matplotlib'`) | Instálalo: `pip install folium matplotlib` |
| El mapa se guarda pero no se abre | Ábrelo tú con doble clic en `reporte/mapa.html`; revisa que el `webbrowser.open` lleve `os.path.abspath(...)` |
| En la gráfica sale un `1e6` abajo | Pasa cuando una tienda vende más de un millón: `plt.ticklabel_format(axis="x", style="plain")` pone los números completos |
| `sqlite3.OperationalError: no such table: sucursales` | No encontró la base: corre el programa desde esta carpeta (`cd`), donde está `pyhero.db` |
