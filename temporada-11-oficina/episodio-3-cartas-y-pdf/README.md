# Episodio 3: Cartas en Word y constancias en PDF

Antes de empezar: `pip install python-docx fpdf2` (ojo: es **python-docx**, aunque en el código se importa como `docx`).

| Archivo | Qué hace |
| --- | --- |
| `reporte/consolidado.xlsx` | El Excel que hizo `juntar.py` en el Episodio 2 (de aquí salen las ventas de cada tienda) |
| `plantilla.docx` | La carta en Word, con los huecos `{{tienda}}`, `{{ventas}}` y `{{lugar}}` (con negritas y verde) |
| `boss_formato_fantasma.py` | El Boss: llena las 10 cartas con `parrafo.text = …` y se pierde el formato |
| `cartas.py` | El arreglo: llena las 10 cartas pedazo por pedazo (`parrafo.runs`), sin perder el formato |
| `constancia.py` | Una constancia en PDF (con fpdf2) para la tienda que quedó en primer lugar |
| `mision.py` | Misión resuelta: una constancia para cada una de las 3 mejores, con su lugar y su medalla |

## Cómo se corre

```bash
python cartas.py
```

```text
carta_01_Centro.docx
carta_02_Polanco.docx
carta_03_Monterrey.docx
carta_04_Guadalajara.docx
carta_05_Cancún.docx
carta_06_Puebla.docx
carta_07_Querétaro.docx
carta_08_Tijuana.docx
carta_09_Mérida.docx
carta_10_León.docx
10 cartas listas
```

En nuestra PC tardó 1.9 segundos (con todo y el arranque de Python). Las cartas quedan en `cartas/`.

```bash
python constancia.py
```

```text
constancias\constancia_Centro.pdf lista
```

## 👾 El Boss: el Formato Fantasma

`boss_formato_fantasma.py` cambia los huecos así:

```python
parrafo.text = parrafo.text.replace(clave, valor)
```

Las 10 cartas salen con el texto correcto… pero la tienda, las ventas y el lugar quedan **sin negritas y sin verde**.

¿Por qué? En Word, cada párrafo está hecho de pedazos (`runs`), y cada pedazo tiene su formato. El párrafo de las
ventas de la plantilla tiene 5:

```text
"¡Felicidades! En noviembre vendieron "   normal
"{{ventas}}"                              negritas y verde
" y quedaron en el lugar "                normal
"{{lugar}}"                               negritas
" de 10 tiendas."                         normal
```

`parrafo.text = …` borra todos los pedazos y deja **uno solo, sin formato** (lo revisamos: el párrafo de
`{{tienda}}` tenía 3 pedazos y quedó en 1).

El arreglo, en `cartas.py`: cambiar el texto pedazo por pedazo. Cada pedazo se queda con su formato.

```python
for parrafo in carta.paragraphs:
    for pedazo in parrafo.runs:
        for clave, valor in datos.items():
            pedazo.text = pedazo.text.replace(clave, valor)
```

⚠️ Para que esto funcione, cada `{{hueco}}` tiene que estar **completo en un solo pedazo**. Si editas la plantilla
en Word, escribe cada hueco de una sola vez (sin corregirlo a la mitad ni cambiarle el formato a una parte).

## Errores reales que te puedes encontrar

| Lo que ves | Por qué | El arreglo |
| --- | --- | --- |
| `ModuleNotFoundError: No module named 'docx'` | No tienes python-docx en el Python con el que corres el script | `pip install python-docx` (el paquete se llama python-docx, no docx) |
| `FileNotFoundError: [Errno 2] No such file or directory: 'reporte/consolidado.xlsx'` | Lo corriste desde otra carpeta | Entra a la carpeta del episodio antes de correrlo |
| `PermissionError: [Errno 13] Permission denied: 'cartas\\carta_01_Centro.docx'` | Tienes esa carta abierta en Word, y Word no deja que nadie más la escriba | Cierra la carta en Word y vuelve a correrlo |
| La carta sale con `{{tienda}}` sin cambiar | En la plantilla, el hueco quedó partido en dos pedazos (lo probamos: `'{{tien'` y `'da}}'`), y ningún pedazo dice `{{tienda}}` completo | Borra el hueco en Word y vuelve a escribirlo de una sola vez |
| `fpdf.errors.FPDFUnicodeEncodingException: Character "🏆" at index 11 in text is outside the range of characters supported by the font used: "helveticaB"` | Las letras que trae fpdf2 (Helvetica, Times, Courier) no tienen emojis | Quita el emoji, o carga una letra Unicode con `pdf.add_font(...)` |

## Misión resuelta

`mision.py` hace una constancia para cada una de las 3 mejores tiendas, con una medalla (un círculo de color con
su lugar adentro: `pdf.ellipse(..., style="F")`):

```text
constancias\constancia_1_Centro.pdf lista
constancias\constancia_2_Polanco.pdf lista
constancias\constancia_3_Monterrey.pdf lista
```
