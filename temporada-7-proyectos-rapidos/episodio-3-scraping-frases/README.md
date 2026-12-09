# Episodio 3: Scraping de frases

| Archivo | Qué hace |
| --- | --- |
| `frases.py` | El código del video: lee las 10 páginas de [quotes.toscrape.com](https://quotes.toscrape.com) (siguiendo el botón "Next →") y guarda las 100 frases en `frases.xlsx` |
| `boss_paginas_escondidas.py` | El Boss: solo lee la primera página, así que solo saca 10 frases |
| `mision.py` | Misión resuelta: solo las frases de un tema (`love`), en `frases_love.xlsx` |

Primero instala las librerías (solo una vez):

```bash
pip install requests beautifulsoup4 pandas openpyxl
```

```text
> python frases.py
Leyendo https://quotes.toscrape.com/
Leyendo https://quotes.toscrape.com/page/2/
...
Leyendo https://quotes.toscrape.com/page/10/
100 frases
¡Excel listo: frases.xlsx!
```

## ¿Qué es el scraping?

Sacar datos de una página web leyendo su HTML, cuando la página no tiene una API. Por dentro, cada frase de la
página es así (recortado):

```html
<div class="quote">
  <span class="text">“The world as we have created it is a process of our thinking. ...”</span>
  <span>by <small class="author">Albert Einstein</small></span>
</div>
```

⚠️ **No todas las páginas dejan que les hagas scraping**: revisa sus términos de uso. quotes.toscrape.com está hecha
justo para practicar, ahí sí se vale. Y no le hagas miles de peticiones seguidas a una página: es como tocarle la puerta
mil veces.

## BeautifulSoup: buscar en el HTML

```python
html = requests.get(URL, timeout=10).text          # la página como texto
sopa = BeautifulSoup(html, "html.parser")          # ahora sí puedes buscar en ella
for cita in sopa.select(".quote"):                 # TODAS las cajitas con class="quote"
    texto = cita.select_one(".text").text          # UNA cosa: el texto de la frase
    autor = cita.select_one(".author").text        # y el autor
```

- El punto en `".quote"` quiere decir **class**: busca los elementos con `class="quote"`.
- `select` regresa una lista con todos; `select_one`, solo el primero (o `None` si no hay).
- `.text` es el texto de adentro, sin las etiquetas.

## 👾 El Boss: las Páginas Escondidas

La página muestra 10 frases… y abajo un botón **Next →**. Las 100 frases vienen en 10 páginas, y sin un loop solo
lees la primera. El botón es un enlace, y su `href` dice cuál página sigue:

```html
<li class="next"><a href="/page/2/">Next <span aria-hidden="true">→</span></a></li>
```

El arreglo es un `while` que sigue el botón hasta que ya no hay:

```python
pagina = "/"
while pagina:                                       # mientras haya página que leer
    html = requests.get(URL + pagina, timeout=10).text
    ...
    siguiente = sopa.select_one(".next a")          # el enlace adentro de class="next"
    pagina = siguiente["href"] if siguiente else None   # en la última página no hay: None y el while termina
```

## Errores comunes

| Error | Solución |
| --- | --- |
| `ModuleNotFoundError: No module named 'bs4'` | Instálalo: `pip install beautifulsoup4` (se instala con ese nombre, pero se importa como `bs4`) |
| `AttributeError: 'NoneType' object has no attribute 'text'` | `select_one` no encontró nada y regresó `None`: revisa el nombre de la clase (con su punto: `".text"`) |
| Sale una lista vacía (0 frases) | El nombre de la clase está mal escrito, o la página cambió su HTML. Abre la página, clic derecho → **Inspeccionar**, y mira cómo se llama |
| `TypeError: 'NoneType' object is not subscriptable` | Hiciste `siguiente["href"]` en la última página, donde no hay botón: usa el `if siguiente else None` |
| El `while` nunca termina | Te faltó cambiar `pagina` adentro del loop |
| `PermissionError` al guardar el Excel | Tienes `frases.xlsx` abierto en Excel: ciérralo y vuelve a correr |

Frases: [quotes.toscrape.com](https://quotes.toscrape.com), una página de práctica de Zyte (frases de GoodReads).
