# 🌐 Temporada 10: Tu Centro de Mando en la web

El Centro de Mando de la [Temporada 6](../temporada-6-proyecto-final) era un menú en la terminal. Aquí lo
convertimos en una **página web** que abres en tu navegador, hecha con **Flask**: la misma base `pyhero.db`, las
mismas 10 Tiendas PyHero, pero ahora con tablas, botones y formularios.

Antes de empezar:

```bash
pip install flask
```

Cómo se corre cada episodio: `python app.py` y abres **http://127.0.0.1:5000** en tu navegador. Para apagar el
servidor, **Ctrl + C** en la terminal.

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | Tu primera página web: qué es un servidor, una ruta y un puerto; `@app.route("/")` y el ranking de las tiendas en el navegador; el Boss es el servidor que no se entera de tus cambios (sin `debug=True`) | [`episodio-1-primera-pagina`](episodio-1-primera-pagina) |
| 2 | Plantillas y tablas: `render_template`, la carpeta `templates/`, `{{ }}` y `{% for %}` para la tabla del ranking, el estilo en `static/` y una página por tienda (`/tienda/León`); el Boss es la tienda que no existe (`/tienda/Oaxaca` → 500), que se arregla con una página 404 | [`episodio-2-plantillas`](episodio-2-plantillas) |
| 3 | Registrar ventas: un formulario (`<form method="post">`), GET y POST, `request.form` y un `UPDATE` a la base; el Boss es la venta doble (F5 reenvía el formulario y cuenta la venta dos veces), que se arregla con `redirect(url_for(...))` | [`episodio-3-formulario`](episodio-3-formulario) |
| 4 | Gráfica, mapa y buscador: la gráfica de la T6 en `static/` (con `matplotlib.use("Agg")`), el mapa de Folium como página y un buscador con `request.args`; el Boss final es el Hacker del Formulario (inyección SQL con `' OR '1'='1`), que se arregla con los `?` de siempre | [`episodio-4-grafica-mapa-buscador`](episodio-4-grafica-mapa-buscador) |

Cada carpeta trae el código del video, listo para correr, su copia de `pyhero.db` y la misión resuelta.
