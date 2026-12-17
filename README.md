# 🎮 PyHero: aprende Python como un videojuego

Código de los videos del canal **PyHero**: un curso de Python desde cero, en español, con estética de videojuego retro. Cada nivel tiene su explicación, su Boss y una misión para ti.

Aquí está **todo el código que sale en los videos**, listo para copiar, correr y modificar, y las **misiones resueltas** (con bonus) para que compares tu solución.

> 📺 Playlist del curso: [link de la playlist]

## El curso

| Nivel | Tema | Carpeta | Qué hay |
| --- | --- | --- | --- |
| 1 | Variables | [`nivel-1-variables`](nivel-1-variables) | Variables, `type()`, mini calculadora |
| 2 | Condicionales | [`nivel-2-condicionales`](nivel-2-condicionales) | `if`, `elif`, `else`, juego de adivinanza |
| 3 | Loops | [`nivel-3-loops`](nivel-3-loops) | `for`, `range()`, `while`, tabla de multiplicar |
| 4 | Funciones | [`nivel-4-funciones`](nivel-4-funciones) | `def`, parámetros, `return`, conversor km → millas |
| 5 | Pandas y Excel | [`nivel-5-pandas-excel`](nivel-5-pandas-excel) | Leer, filtrar y agrupar un Excel, reporte automático |

En cada carpeta:

- `ejemplos.py`: el código del video, en el mismo orden.
- `mision.py`: la misión del nivel resuelta, con el bonus.
- (Nivel 5) `ventas.xlsx` y `gastos.xlsx`: los archivos de ejemplo.

## Temporada 2: Gráficas

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | Tu primera gráfica: líneas | [`temporada-2-graficas/episodio-1-lineas`](temporada-2-graficas/episodio-1-lineas) |
| 2 | Gráficas de barras con datos de Excel | [`temporada-2-graficas/episodio-2-barras`](temporada-2-graficas/episodio-2-barras) |
| 3 | Gráficas de pastel: qué parte le toca a cada uno | [`temporada-2-graficas/episodio-3-pastel`](temporada-2-graficas/episodio-3-pastel) |
| 4 | Boss final: tu dashboard (varias gráficas en una imagen) | [`temporada-2-graficas/episodio-4-dashboard`](temporada-2-graficas/episodio-4-dashboard) |

## Temporada 3: Mapas

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | Tu primer mapa: latitud, longitud y zoom | [`temporada-3-mapas/episodio-1-primer-mapa`](temporada-3-mapas/episodio-1-primer-mapa) |
| 2 | Marcadores y popups: pines con mensaje y un `for` | [`temporada-3-mapas/episodio-2-marcadores`](temporada-3-mapas/episodio-2-marcadores) |
| 3 | Del Excel al mapa: un pin por cada fila, con su color según las ventas | [`temporada-3-mapas/episodio-3-excel-al-mapa`](temporada-3-mapas/episodio-3-excel-al-mapa) |
| 4 | Boss final: mapa de calor y capas que se prenden y apagan | [`temporada-3-mapas/episodio-4-mapa-de-calor`](temporada-3-mapas/episodio-4-mapa-de-calor) |

## Temporada 4: Bases de datos

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | Tu primera base de datos: tablas, `CREATE TABLE`, `INSERT` y `commit` | [`temporada-4-bases-de-datos/episodio-1-primera-base`](temporada-4-bases-de-datos/episodio-1-primera-base) |
| 2 | Guardar y leer muchos datos: tuplas, huecos `?`, `executemany` y un `for` para leer | [`temporada-4-bases-de-datos/episodio-2-muchos-datos`](temporada-4-bases-de-datos/episodio-2-muchos-datos) |
| 3 | Pregúntale a tu base: `WHERE`, `ORDER BY`, `LIMIT`, `UPDATE` y `DELETE` (con copia de respaldo) | [`temporada-4-bases-de-datos/episodio-3-preguntale-a-tu-base`](temporada-4-bases-de-datos/episodio-3-preguntale-a-tu-base) |
| 4 | Boss final: el Reporte Automático: `to_sql`, `read_sql`, `GROUP BY` y del Excel a la base… y de vuelta a Excel con su gráfica | [`temporada-4-bases-de-datos/episodio-4-reporte-automatico`](temporada-4-bases-de-datos/episodio-4-reporte-automatico) |

## Temporada 5: Tu propio videojuego (Pygame)

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | Tu primera ventana: el game loop, los eventos y `pygame.QUIT` | [`temporada-5-pygame/episodio-1-primera-ventana`](temporada-5-pygame/episodio-1-primera-ventana) |
| 2 | Dibujar y mover: coordenadas, `Rect`, `draw.rect`/`draw.circle` y las flechas | [`temporada-5-pygame/episodio-2-dibujar-y-mover`](temporada-5-pygame/episodio-2-dibujar-y-mover) |
| 3 | Sprites, monedas y choques: `image.load`, `blit`, `random.randint`, `colliderect` y el marcador | [`temporada-5-pygame/episodio-3-sprites-y-monedas`](temporada-5-pygame/episodio-3-sprites-y-monedas) |
| 4 | Boss final, tu propio juego: una lista de bugs, sonidos, vidas, GAME OVER y `reiniciar()` | [`temporada-5-pygame/episodio-4-tu-propio-juego`](temporada-5-pygame/episodio-4-tu-propio-juego) |

## Temporada 6: Proyecto final (el Centro de Mando PyHero)

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | El plan y el menú: `input()`, el loop `while corriendo`, una función por opción y el ranking desde la base | [`temporada-6-proyecto-final/episodio-1-el-menu`](temporada-6-proyecto-final/episodio-1-el-menu) |
| 2 | Registrar una venta: `int(input(...))`, `UPDATE ... SET ventas = ventas + ?`, `commit()` y `try/except` para el usuario travieso | [`temporada-6-proyecto-final/episodio-2-registrar-venta`](temporada-6-proyecto-final/episodio-2-registrar-venta) |
| 3 | Gráfica y mapa desde la base: `pd.read_sql`, gráfica de barras, mapa de Folium que se abre solo con `webbrowser.open` y la carpeta `reporte/` con `os.makedirs` | [`temporada-6-proyecto-final/episodio-3-grafica-y-mapa`](temporada-6-proyecto-final/episodio-3-grafica-y-mapa) |
| 4 | El reporte completo (Boss final): un Excel de dos hojas con `pd.ExcelWriter`, la gráfica y el mapa en una carpeta con la fecha (`datetime.now().strftime`) y la opción Descanso con tu juego | [`temporada-6-proyecto-final/episodio-4-reporte-completo`](temporada-6-proyecto-final/episodio-4-reporte-completo) |

## Temporada 7: Proyectos rápidos (Python que habla con internet)

Antes de empezar: `pip install requests` (para el scraping, `pip install beautifulsoup4`, y para el correo, `pip install aiosmtpd`).

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | El clima con una API: `requests.get` con `params` y `timeout`, `.json()`, un diccionario adentro de otro y `try/except` para cuando no hay internet | [`temporada-7-proyectos-rapidos/episodio-1-clima-api`](temporada-7-proyectos-rapidos/episodio-1-clima-api) |
| 2 | El dólar hoy: la API de Frankfurter, `float(input(...))`, dos `except` y `:,.2f` para los decimales infinitos | [`temporada-7-proyectos-rapidos/episodio-2-dolar-hoy`](temporada-7-proyectos-rapidos/episodio-2-dolar-hoy) |
| 3 | Scraping de frases: `BeautifulSoup`, `select` y `select_one` con clases, las 100 frases a Excel y un `while` que sigue el botón "Next" | [`temporada-7-proyectos-rapidos/episodio-3-scraping-frases`](temporada-7-proyectos-rapidos/episodio-3-scraping-frases) |
| 4 | Manda tu reporte por correo: `smtplib` y `EmailMessage` con el Excel adjunto, un servidor de prueba en tu PC, Gmail con contraseña de aplicación y la contraseña fuera del código con `os.environ` | [`temporada-7-proyectos-rapidos/episodio-4-correo-reporte`](temporada-7-proyectos-rapidos/episodio-4-correo-reporte) |

## Temporada 8: La IA como tu compañera de programación

Tu propia IA, gratis y en tu computadora, con [Ollama](https://ollama.com). Antes: instala Ollama y `ollama pull qwen2.5:3b`.
Más detalles en [`temporada-8-ia`](temporada-8-ia).

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | Tu IA local desde Python: `requests.post` a Ollama con `json=`, `"stream": False`, `["response"]`; la IA no conoce tus datos y se equivoca al comparar: las cuentas las hace Python (SQL) y las palabras, la IA | [`temporada-8-ia/episodio-1-ia-local`](temporada-8-ia/episodio-1-ia-local) |
| 2 | Prompts que sí funcionan: rol + datos + formato, `temperature`, las 100 frases de la T7 clasificadas a Excel; la IA contesta el JSON envuelto en ```` ```json ```` y `json.loads` truena: `"format": "json"` y `try/except` | [`temporada-8-ia/episodio-2-prompts`](temporada-8-ia/episodio-2-prompts) |
| 3 | La IA como copiloto: pedirle una función (`re.search` saca el código), que te explique un error real, y probar todo con `assert`; su función truena y al "arreglarla" esconde el error: el arreglo lo escribes tú | [`temporada-8-ia/episodio-3-copiloto`](temporada-8-ia/episodio-3-copiloto) |
| 4 | Boss final, el asistente del Centro de Mando: le preguntas en español, la IA escribe el SQL, Python lo corre y la IA lo explica; la IA escribe un `DELETE` que borra 6 tiendas: dos candados (solo `SELECT` y la base en solo lectura, `mode=ro`) | [`temporada-8-ia/episodio-4-asistente`](temporada-8-ia/episodio-4-asistente) |

## Temporada 9: El mismo programa en 5 lenguajes

El mismo programa en Python, JavaScript, C#, Java y C: cuánto cuesta escribirlo, qué tan rápido corre y qué tan
robusto es. Antes: instala Node.js, el .NET SDK, un JDK y GCC. Más detalles en
[`temporada-9-lenguajes`](temporada-9-lenguajes).

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | Hola mundo en 5 lenguajes: compilar contra interpretar, tipos, llaves y punto y coma; con la edad entre comillas, C#, Java y C se quejan al compilar, Python truena al correr y JavaScript dice que 15 + 5 = 155 | [`temporada-9-lenguajes/episodio-1-hola-mundo`](temporada-9-lenguajes/episodio-1-hola-mundo) |
| 2 | La carrera de velocidad: los primos menores que 2,000,000 en los 5, cronometrados por dentro, 5 corridas y la mediana (Python 10.78 s; JavaScript, Java y C 0.25 s; C# 0.34 s); el Boss mide con un reloj de afuera | [`temporada-9-lenguajes/episodio-2-carrera`](temporada-9-lenguajes/episodio-2-carrera) |
| 3 | ¿Qué tan robusto es? `"mil"` donde va un número, `10 / 0`, el sexto de una lista de 3 y `2147483647 + 1` en los 5: Python, C# y Java truenan con un mensaje claro, JavaScript sigue con `NaN`, `Infinity` y `undefined`, y C sigue con basura o se cierra en silencio; el Boss es el número que da la vuelta (`-2147483648`) | [`temporada-9-lenguajes/episodio-3-robustez`](temporada-9-lenguajes/episodio-3-robustez) |
| 4 | ¿Cuál elijo? La tabla final de la temporada en Python (líneas, pasos, carrera y qué pasa si algo sale mal), para qué sirve cada lenguaje y el Boss del Fanático que contesta "Python" para todo; se arregla con un diccionario de proyectos | [`temporada-9-lenguajes/episodio-4-cual-elijo`](temporada-9-lenguajes/episodio-4-cual-elijo) |

## Temporada 10: Tu Centro de Mando en la web (Flask)

El Centro de Mando de la Temporada 6, convertido en una página web con Flask. Instala Flask con `pip install flask`.
Todo en [`temporada-10-web`](temporada-10-web).

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | Tu primera página web: qué es un servidor, una ruta y un puerto; `@app.route("/")` y el ranking de las tiendas en el navegador; el Boss es el servidor que no se entera de tus cambios (sin `debug=True`) | [`temporada-10-web/episodio-1-primera-pagina`](temporada-10-web/episodio-1-primera-pagina) |
| 2 | Plantillas y tablas: `render_template`, la carpeta `templates/`, `{{ }}` y `{% for %}` para la tabla del ranking, el estilo en `static/` y una página por tienda (`/tienda/León`); el Boss es la tienda que no existe (`/tienda/Oaxaca` → 500), que se arregla con una página 404 | [`temporada-10-web/episodio-2-plantillas`](temporada-10-web/episodio-2-plantillas) |
| 3 | Registrar ventas: un formulario (`<form method="post">`), GET y POST, `request.form` y un `UPDATE` a la base; el Boss es la venta doble (F5 reenvía el formulario y cuenta la venta dos veces), que se arregla con `redirect(url_for(...))` | [`temporada-10-web/episodio-3-formulario`](temporada-10-web/episodio-3-formulario) |
| 4 | Gráfica, mapa y buscador: la gráfica de la T6 en `static/` (con `matplotlib.use("Agg")`), el mapa de Folium como página y un buscador con `request.args`; el Boss final es el Hacker del Formulario (inyección SQL con `' OR '1'='1`), que se arregla con los `?` de siempre | [`temporada-10-web/episodio-4-grafica-mapa-buscador`](temporada-10-web/episodio-4-grafica-mapa-buscador) |

## Temporada 11: Automatiza tu oficina

Python hace solo el trabajo de oficina: ordena archivos, junta Excel, hace cartas en Word y PDF y manda el reporte
por correo. Instala lo que falta con `pip install python-docx fpdf2`. Todo en [`temporada-11-oficina`](temporada-11-oficina).

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | Ordena tus archivos: `pathlib` (`Path`, `glob`, `stem`, `suffix`), un simulacro antes de mover nada y `shutil.move`; el Boss es el Archivo Devorador (dos archivos con el mismo nombre nuevo: `shutil.move` pisa el primero sin avisar), que se arregla con `if destino.exists()` | [`temporada-11-oficina/episodio-1-ordena-archivos`](temporada-11-oficina/episodio-1-ordena-archivos) |
| 2 | Junta 10 Excel en uno: `pd.read_excel` en un `for`, `pd.concat`, el resumen con `groupby` y un Excel de dos hojas con formato (`ExcelWriter` y openpyxl); el Boss es el Excel que se Come a Sí Mismo (guardado en la misma carpeta, el total crece cada vez que lo corres), que se arregla guardando en `reporte/` | [`temporada-11-oficina/episodio-2-junta-excel`](temporada-11-oficina/episodio-2-junta-excel) |
| 3 | Cartas en Word y constancias en PDF: una carta por tienda con una plantilla de Word (`python-docx`, huecos `{{tienda}}`, `{{ventas}}` y `{{lugar}}`) y una constancia en PDF (`fpdf2`); el Boss es el Formato Fantasma (`parrafo.text = …` borra las negritas y el color), que se arregla cambiando el texto pedazo por pedazo (`parrafo.runs`) | [`temporada-11-oficina/episodio-3-cartas-y-pdf`](temporada-11-oficina/episodio-3-cartas-y-pdf) |
| 4 | El robot de la oficina (Boss final): `robot.py` ordena, junta, hace un reporte en PDF con la gráfica (`plt.savefig` + `pdf.image`) y lo manda por correo con el PDF adjunto; el Programador de tareas de Windows lo arranca el día 1 de cada mes. El Boss es el Robot Perdido (con rutas relativas, arrancado desde `C:\Windows\System32` no encuentra ningún reporte), que se arregla con `CARPETA = Path(__file__).parent` | [`temporada-11-oficina/episodio-4-robot-oficina`](temporada-11-oficina/episodio-4-robot-oficina) |

## Temporada 12: Machine learning básico

Python aprende de las ventas de enero a noviembre y predice las de diciembre, con scikit-learn. Instala lo que
falta con `pip install scikit-learn`. Todo en [`temporada-12-machine-learning`](temporada-12-machine-learning).

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | Tu primera predicción: la gráfica de puntos, `LinearRegression`, `fit` para aprender y `predict` para predecir; el Boss es la Dimensión Perdida (con un solo corchete la `X` no es una tabla y `fit` truena con `ValueError`), que se arregla con doble corchete | [`temporada-12-machine-learning/episodio-1-primera-prediccion`](temporada-12-machine-learning/episodio-1-primera-prediccion) |
| 2 | ¿Qué tan bueno es tu modelo?: `train_test_split` (días para aprender y para el examen), `score` y `mean_absolute_error`, y el árbol de decisión; el Boss es el Modelo Tramposo (un árbol sin límite saca 0.99 con lo que ya vio y 0.65 en el examen: sobreajuste), que se arregla con `max_depth` y calificando siempre con datos nuevos | [`temporada-12-machine-learning/episodio-2-que-tan-bueno`](temporada-12-machine-learning/episodio-2-que-tan-bueno) |
| 3 | ¿Será día récord?: clasificar (sí o no) con `LogisticRegression`, `predict_proba` y `stratify`; el Boss es el Modelo Flojo (95% de aciertos, pero de 43 días récord atrapó 0), que se descubre con la matriz de confusión y se arregla con `class_weight="balanced"` | [`temporada-12-machine-learning/episodio-3-dia-record`](temporada-12-machine-learning/episodio-3-dia-record) |
| 4 | El pronóstico de diciembre (Boss final): `get_dummies` para las 10 tiendas, `RandomForestRegressor` contra la recta, la tabla del futuro con `date_range` y `merge(how="cross")`, y `joblib.dump`/`joblib.load`; el Boss es el Espía del Futuro (con los clientes saca 0.96… pero ese dato no existe antes del día) | [`temporada-12-machine-learning/episodio-4-pronostico-diciembre`](temporada-12-machine-learning/episodio-4-pronostico-diciembre) |

## Temporada 13: Facturas del SAT

Python lee los XML de tus facturas (CFDI), los junta en un Excel y saca tus gastos y tu IVA, sin instalar nada
nuevo. Las facturas son de ejemplo (datos inventados). Todo en [`temporada-13-facturas-sat`](temporada-13-facturas-sat).

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | Abre tu primera factura: qué es un XML, `ET.parse`, `getroot` y `get`, y las partes de un CFDI; el Boss es el Namespace Invisible (`find("Emisor")` da `None`), que se arregla con el diccionario `ns` | [`temporada-13-facturas-sat/episodio-1-primera-factura`](temporada-13-facturas-sat/episodio-1-primera-factura) |
| 2 | Todas tus facturas en un Excel: `Path.glob`, un diccionario por factura, `float` para sumar y `to_excel`; el Boss es la Factura Gemela (120 facturas pero 119 UUID: la misma factura bajada dos veces, "(1).xml"), que se arregla con `drop_duplicates("UUID")` | [`temporada-13-facturas-sat/episodio-2-facturas-a-excel`](temporada-13-facturas-sat/episodio-2-facturas-a-excel) |
| 3 | ¿Cuánto IVA pagaste?: subtotal + IVA = total, `TotalImpuestosTrasladados` y el IVA de cada proveedor con `groupby`; el Boss es el Dólar Disfrazado (facturas en dólares sumadas como pesos: "un año de servidores: $574.20"), que se arregla con el `TipoCambio` y `get("TipoCambio", "1")` | [`temporada-13-facturas-sat/episodio-3-cuanto-iva`](temporada-13-facturas-sat/episodio-3-cuanto-iva) |
| 4 | El reporte del año (Boss final): el Boss es el XML Roto (una factura cortada a la mitad: `ParseError` y el programa entero se cae), que se arregla con `try`/`except ET.ParseError` y `continue`; resúmenes por mes y por proveedor, y `pd.ExcelWriter` con tres hojas más la gráfica del año | [`temporada-13-facturas-sat/episodio-4-reporte-anual`](temporada-13-facturas-sat/episodio-4-reporte-anual) |

## Proyectos

Proyectos completos y funcionales que puedes adaptar a tu trabajo:

| Proyecto | Qué hace |
| --- | --- |
| [🗺️ Mapa de sucursales](proyectos/mapa-sucursales) | Mapa interactivo con marcadores por color, mapa de calor y leyenda (Pandas + Folium) |

## Cómo empezar

1. Instala **Python 3** desde [python.org](https://www.python.org/downloads/). En Windows, marca la casilla **"Add Python to PATH"**.
2. Descarga este repositorio: botón verde **Code → Download ZIP**, y descomprímelo.
3. Instala las librerías (solo hacen falta para el Nivel 5, las Temporadas 2 a 7 y los proyectos):

   ```bash
   pip install -r requirements.txt
   ```

4. Abre una terminal **dentro de la carpeta** del nivel y corre el archivo:

   ```bash
   cd nivel-3-loops
   python ejemplos.py
   ```

> 💡 Si un loop no se detiene (loop infinito), presiona **Ctrl + C** en la terminal.

## Licencia

Código libre bajo la licencia MIT: úsalo, cámbialo y compártelo.
