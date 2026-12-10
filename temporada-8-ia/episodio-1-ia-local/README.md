# Episodio 1: Tu IA local desde Python

| Archivo | Qué hace |
| --- | --- |
| `pregunta.py` | El código del video: le haces una pregunta a tu IA (Ollama, en tu PC) y te contesta |
| `boss_ia_que_inventa.py` | El Boss: le pasas los datos de tus tiendas y le preguntas cuál vendió más… y contesta muy segura, pero mal |
| `ia_con_datos.py` | El arreglo: Python saca la tienda que más vendió con SQL, y la IA solo escribe el mensaje de felicitación |
| `mision.py` | Misión resuelta: le preguntas 3 veces cuál tienda tiene más clientes y lo compruebas con SQL |
| `pyhero.db` | La base de datos de la Temporada 4: las 10 Tiendas PyHero |

Antes: instala [Ollama](https://ollama.com/download) y baja el modelo (solo una vez):

```bash
ollama pull qwen2.5:3b
```

```text
> python pregunta.py
Pregúntale a tu IA: ¿Qué es Python? Contesta en dos frases.
Python es un lenguaje de programación interpretado ampliamente utilizado en una variedad de aplicaciones, que se
caracteriza por su sintaxis clara y legible. También es conocido por su capacidad de ser utilizado en múltiples
dominios, desde desarrollo web hasta análisis de datos y inteligencia artificial.
```

Tu respuesta va a ser otra: la IA no contesta igual dos veces.

## ¿Cómo le hablas a tu IA?

Ollama deja a tu IA escuchando en `http://localhost:11434` (`localhost` = tu propia computadora). Le mandas la
pregunta con `requests.post`:

```python
datos = {
    "model": "qwen2.5:3b",
    "prompt": pregunta,
    "stream": False,  # la respuesta completa, de un jalón
}
respuesta = requests.post(URL, json=datos, timeout=300)
print(respuesta.json()["response"])
```

- `post` (y no `get`) porque **le mandas** algo: la pregunta.
- `json=datos` manda el diccionario como JSON.
- `"stream": False`: sin esto, Ollama te manda la respuesta palabra por palabra (para que se vaya viendo).
- `timeout=300`: la primera vez tarda más, porque carga el modelo en la memoria. En una PC sin tarjeta de video,
  bastante más.

Ollama contesta con este JSON (recortado); lo que dijo la IA está en `"response"`:

```json
{
  "model": "qwen2.5:3b",
  "response": "Python es un lenguaje de programación de alto nivel…",
  "done": true,
  "total_duration": 503345800
}
```

## 👾 El Boss: la IA que Inventa

La IA **no conoce tus datos**. Le preguntamos "¿Cuál de las Tiendas PyHero vendió más?" y contestó, muy segura, que
PyHero "es un juego de realidad virtual" de una empresa de videojuegos. ¡Se lo inventó!

¿Y si le pasas los datos de tu base en la pregunta? Lo corrimos 5 veces (`boss_ia_que_inventa.py`):

```text
La tienda que vendió más productos y está ubicada en la ciudad de Cancún.
La tienda que vendió más productos y está en la ciudad de Cancún.
La tienda que vendió más productos está en la ciudad de Cancún, con ventas de 370000.
La tienda que vendió más productos y está ubicada en la ciudad de Ciudad de México.
La tienda que vendió más productos y está ubicada en la ciudad de Ciudad de México.
```

La que más vendió es la **Tienda PyHero Centro** (Ciudad de México, $820,000). Cancún vendió $370,000. Tres de cinco,
mal… y siempre con mucha seguridad.

Un modelo de lenguaje es un **autocompletado gigante**: escribe lo que *suena* bien, no hace cuentas. El arreglo:
**las cuentas las hace Python; las palabras, la IA**.

```python
cursor.execute("SELECT nombre, ciudad, ventas FROM sucursales ORDER BY ventas DESC LIMIT 1")
nombre, ciudad, ventas = cursor.fetchone()

pregunta = (f"Escribe un mensaje corto y alegre (dos frases) para felicitar al equipo de la {nombre}, "
            f"en {ciudad}, por ser la tienda que más vendió: ${ventas:,} pesos.")
```

```text
> python ia_con_datos.py
La que más vendió: Tienda PyHero Centro (Ciudad de México), $820,000
¡Felicidades a todo el equipo de PyHero Centro! ¡Es un honor para ustedes ser la tienda que más vendió en Ciudad de
México con $820,000 pesos! ¡Celebraremos juntos esta victoria!
```

## Errores comunes

| Error | Solución |
| --- | --- |
| `requests.exceptions.ConnectionError` (`[Errno 10061] ... denegó expresamente dicha conexión`) | Ollama no está prendido. Ábrelo (o en una terminal: `ollama serve`) y vuelve a correr tu programa |
| `KeyError: 'response'` | Ollama contestó un error, casi siempre `model 'qwen2.5:3b' not found`: baja el modelo con `ollama pull qwen2.5:3b` (y revisa que el nombre esté bien escrito). Imprime `respuesta.json()` para ver qué dijo |
| `requests.exceptions.ReadTimeout` | La IA tardó más que tu `timeout` (pasa la primera vez, o en una PC lenta). Súbele al `timeout` |
| `ModuleNotFoundError: No module named 'requests'` | Instálalo: `pip install requests` |
| `sqlite3.OperationalError: no such table: sucursales` | Corre el programa desde esta carpeta, donde está `pyhero.db` |
| La IA contesta otra cosa cada vez | Es normal: así funcionan. Por eso **las cuentas, con Python** |
