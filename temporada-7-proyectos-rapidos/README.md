# 🌐 Temporada 7: Proyectos rápidos, Python que habla con internet

Un proyecto completo en cada episodio, de los que se arman en una sola sentada: Python que le pregunta cosas a
internet, que saca datos de páginas web y que manda correos. Todo **gratis y sin clave**.

Antes de empezar, instala la librería para hablar con internet:

```bash
pip install requests
```

Para el Episodio 3 (scraping), también: `pip install beautifulsoup4`.
Para el Episodio 4 (correo), el servidor de prueba: `pip install aiosmtpd`.

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | El clima con una API: `requests.get` con `params` y `timeout`, `.json()`, un diccionario adentro de otro y `try/except` para cuando no hay internet | [`episodio-1-clima-api`](episodio-1-clima-api) |
| 2 | El dólar hoy: la API de Frankfurter, `float(input(...))`, dos `except` y `:,.2f` para los decimales infinitos | [`episodio-2-dolar-hoy`](episodio-2-dolar-hoy) |
| 3 | Scraping de frases: `BeautifulSoup`, `select` y `select_one` con clases, las 100 frases a Excel y un `while` que sigue el botón "Next" | [`episodio-3-scraping-frases`](episodio-3-scraping-frases) |
| 4 | Manda tu reporte por correo: `smtplib` y `EmailMessage` con el Excel adjunto, un servidor de prueba en tu PC, Gmail con contraseña de aplicación y la contraseña fuera del código con `os.environ` | [`episodio-4-correo-reporte`](episodio-4-correo-reporte) |

Cada carpeta trae el código del video, listo para correr, y la misión resuelta.
