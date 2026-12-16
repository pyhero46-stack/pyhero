# Episodio 3: Registrar ventas desde el navegador

| Archivo | Qué hace |
| --- | --- |
| `app.py` | Lo del Ep. 2 más `/vender`: un formulario para escoger la tienda y escribir la venta; Python la suma en la base y te regresa al ranking |
| `templates/vender.html` | El formulario: un `<select>` con las tiendas, una cajita para la venta y el botón Registrar |
| `boss_venta_doble.py` + `templates/listo.html` | El Boss: después de registrar, enseña "¡Venta registrada!" en la misma página del POST |
| `mision.py` + `templates/mision_vender.html` | Misión resuelta: no acepta "mil", "-5" ni "0" (te avisa en rojo) |
| `static/estilo.css` | Los colores PyHero, ahora también para el formulario |
| `pyhero.db` | La base de las Tiendas PyHero |

## Cómo se corre

```bash
python app.py
```

Y abres **http://127.0.0.1:5000/vender**. Ojo: cada venta que registres se queda guardada en `pyhero.db`. Si quieres
empezar de cero, vuelve a bajar la base del repositorio.

## GET y POST

- **GET** = "dame la página". Es lo que pasa cuando escribes la dirección o le das clic a un enlace: sale el formulario.
- **POST** = "aquí te mando datos". Es lo que pasa cuando le das al botón Registrar.

Por eso la ruta acepta las dos: `methods=["GET", "POST"]`, y adentro se pregunta `if request.method == "POST":`.
Lo que escribiste llega en `request.form`, con el `name` de cada cajita: `request.form["tienda"]` y
`request.form["venta"]`.

```text
Venta registrada: Tienda PyHero León +$50,000
127.0.0.1 - - [16/Dec/2026 11:25:53] "POST /vender HTTP/1.1" 302 -
127.0.0.1 - - [16/Dec/2026 11:25:53] "GET / HTTP/1.1" 200 -
```

`302` es un **redirect**: "ya quedó, ahora ve a `/`". El navegador va solito al ranking.

## 👾 El Boss: la Venta Doble

En `boss_venta_doble.py`, después de registrar, la misma respuesta del POST enseña "¡Venta registrada!". Parece
bien... hasta que le das **F5**. Recargar repite lo último que hizo el navegador, y lo último fue **mandar el
formulario**. El navegador te pregunta si quieres reenviarlo; si le dices que sí (o le diste doble clic al botón):

```text
Venta registrada: Tienda PyHero León +$50,000
127.0.0.1 - - [16/Dec/2026 11:26:02] "POST /vender HTTP/1.1" 200 -
Venta registrada: Tienda PyHero León +$50,000
127.0.0.1 - - [16/Dec/2026 11:26:06] "POST /vender HTTP/1.1" 200 -
```

¡Una venta de $50,000 contada dos veces! León queda con $250,000 en vez de $200,000 (y hasta sube un lugar).

El arreglo (en `app.py`): después de un POST que guarda algo, **redirect**. Así lo último que hizo el navegador es
un GET al ranking, y F5 solo vuelve a pedir el ranking:

```python
return redirect(url_for("inicio"))  # al ranking: así F5 ya no repite la venta
```

## Errores reales que te puedes encontrar

| Lo que ves | Por qué | El arreglo |
| --- | --- | --- |
| `405 Method Not Allowed` al darle Registrar | La ruta no dice `methods=["GET", "POST"]`: solo acepta GET | `@app.route("/vender", methods=["GET", "POST"])` |
| `werkzeug.exceptions.BadRequestKeyError` | Pediste `request.form["venta"]` pero la cajita no tiene `name="venta"` | El `name` del HTML y el de Python tienen que ser iguales |
| `ValueError: invalid literal for int() with base 10: 'mil'` (y un 500) | Alguien escribió letras en la venta y `int()` no las entiende | La misión: revisa con `isdigit()` antes de convertir |

## Misión resuelta

`mision.py` revisa la venta antes de guardarla:

```python
texto = request.form["venta"]
if not texto.isdigit() or int(texto) <= 0:  # "mil", "-5", "0"... no son ventas
    error = f'"{texto}" no es una venta: escribe un número mayor que 0'
    return render_template("mision_vender.html", tiendas=leer_tiendas(), error=error), 400
```

```text
127.0.0.1 - - [16/Dec/2026 11:26:15] "POST /vender HTTP/1.1" 400 -
```

`400` quiere decir "lo que me mandaste está mal": no truena el servidor, y el formulario te dice qué corregir.
