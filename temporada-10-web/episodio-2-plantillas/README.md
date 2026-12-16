# Episodio 2: Plantillas y tablas

| Archivo | Qué hace |
| --- | --- |
| `app.py` | El ranking en una tabla con estilo (`render_template`) y una página por tienda: `/tienda/Centro`, `/tienda/León`… |
| `templates/inicio.html` | La plantilla del ranking: `{% for %}` arma un renglón de la tabla por cada tienda |
| `templates/tienda.html` | La plantilla de una tienda: `{{ nombre }}`, `{{ ciudad }}` y sus ventas |
| `templates/no_existe.html` | La página de "esa tienda no existe" (el arreglo del Boss) |
| `static/estilo.css` | Los colores PyHero: fondo oscuro, títulos amarillos y enlaces azules |
| `boss_tienda_que_no_existe.py` | El Boss: la página de una tienda que no revisa si la tienda existe |
| `mision.py` + `templates/mision_*.html` | Misión resuelta: los clientes en la página de cada tienda y la #1 de dorado con 🏆 |
| `pyhero.db` | La base de las Tiendas PyHero |

## Cómo se corre

```bash
python app.py
```

Y abres **http://127.0.0.1:5000**. Dale clic al nombre de una tienda para ver su página.

## Las carpetas que Flask busca solito

```text
episodio-2-plantillas/
├── app.py
├── templates/      ← aquí van los .html (render_template los busca aquí)
└── static/         ← aquí van el .css y las imágenes (se piden con /static/…)
```

La terminal anota también el estilo, porque el navegador lo pide aparte:

```text
127.0.0.1 - - [16/Dec/2026 11:10:00] "GET /static/estilo.css HTTP/1.1" 200 -
```

## Plantillas: `{{ }}` y `{% %}`

- `{{ nombre }}` pone el valor de una variable que le pasaste a `render_template`.
- `{% for nombre, ventas in tiendas %}` … `{% endfor %}` repite un pedazo de HTML por cada tienda.
- `loop.index` es el número de vuelta del `for` (empieza en 1): con eso sale el lugar del ranking.

## 👾 El Boss: la Tienda que no Existe

En `boss_tienda_que_no_existe.py`, la página de una tienda hace esto:

```python
nombre, ciudad, ventas = cursor.fetchone()
```

Con `/tienda/León` funciona. Pero alguien escribe `/tienda/Oaxaca`, que no es una Tienda PyHero: `fetchone()`
regresa `None` y **la página truena**:

```text
127.0.0.1 - - [16/Dec/2026 11:11:00] "GET /tienda/Oaxaca HTTP/1.1" 500 -
  File "…\boss_tienda_que_no_existe.py", line 29, in tienda
    nombre, ciudad, ventas = cursor.fetchone()  # 👾 ¿y si esa tienda no existe?
TypeError: cannot unpack non-iterable NoneType object
```

`500` quiere decir "el servidor tronó". Como tenemos `debug=True`, el navegador enseña el error completo (en una
página pública, nunca: ahí sale "Internal Server Error").

El arreglo (en `app.py`): revisar antes de desempacar, y contestar con la página de "no existe" y el código `404`
("no encontré eso"):

```python
fila = cursor.fetchone()
conexion.close()
if fila is None:  # esa tienda no existe
    return render_template("no_existe.html", clave=clave), 404
nombre, ciudad, ventas = fila
```

```text
127.0.0.1 - - [16/Dec/2026 11:10:05] "GET /tienda/Oaxaca HTTP/1.1" 404 -
```

## Errores reales que te puedes encontrar

| Lo que ves | Por qué | El arreglo |
| --- | --- | --- |
| `jinja2.exceptions.TemplateNotFound: inicio.html` | El `.html` no está dentro de una carpeta que se llame exactamente `templates` | Mueve tus plantillas a `templates/` |
| La página sale sin colores | El `.css` no está en `static/`, o el `href` no empieza con `/static/` | `<link rel="stylesheet" href="/static/estilo.css">` |
| `TypeError: cannot unpack non-iterable NoneType object` | Pediste una tienda que no existe y no revisaste el `None` | `if fila is None:` antes de desempacar |

## Misión resuelta

`mision.py` agrega los clientes a la página de cada tienda, y `mision_inicio.html` pinta de dorado a la #1:

```html
<tr {% if loop.index == 1 %}class="oro"{% endif %}>
  <td>{% if loop.index == 1 %}🏆{% else %}{{ loop.index }}{% endif %}</td>
```
