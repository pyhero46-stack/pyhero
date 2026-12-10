# Episodio 2: Prompts que sí funcionan

| Archivo | Qué hace |
| --- | --- |
| `prompts.py` | Un prompt vago contra un buen prompt (rol + datos + formato), con la misma frase |
| `temperatura.py` | La misma pregunta con `temperature` 0 (siempre lo mismo) y 1.5 (creativa) |
| `boss_respuesta_rebelde.py` | El Boss: pides el JSON con palabras… y `json.loads` truena |
| `clasificar.py` | El arreglo: `format="json"` y `try/except`; clasifica y resume las 100 frases y las guarda en Excel |
| `mision.py` | Misión resuelta: positiva o negativa, en una columna nueva `sentimiento` |
| `frases.xlsx` | Las 100 frases que sacaste de internet en la Temporada 7 (Episodio 3) |

Antes: Ollama prendido con el modelo `qwen2.5:3b` (mira el README de la temporada) y `pip install requests pandas openpyxl`.

## Un buen prompt: rol + datos + formato

```python
bueno = (
    "Eres un bibliotecario que ordena frases célebres.\n"                       # el rol
    f"Frase: {frase}\n"                                                         # los datos
    "Clasifícala en UNO de estos temas: amor, vida, humor, amistad, libros.\n"
    "Contesta SOLO con el tema, en minúsculas."                                 # el formato
)
```

Con el prompt vago ("¿De qué trata esta frase?") la IA nos soltó un párrafo enorme. Con el bueno contestó una sola
palabra:

```text
--- Prompt BUENO:
vida
```

## `temperature`: seria o creativa

```python
datos = {"model": MODELO, "prompt": prompt, "stream": False,
         "options": {"temperature": temperatura}}
```

```text
> python temperatura.py
temperature 0: Arcade Nexus
temperature 0: Arcade Nexus
temperature 0: Arcade Nexus
temperature 1.5: Gamewave
temperature 1.5: Gametronics
temperature 1.5: Gamewave
```

En `0` contesta siempre lo mismo; más alta, se pone creativa. Para clasificar quieres que sea seria: `0`.

## 👾 El Boss: la Respuesta Rebelde

Le pedimos el JSON con palabras ("Dame la respuesta en JSON…") y contestó así (el `"response"` real de Ollama):

````text
```json
{
  "tema": "vida",
  "resumen": "Nuestra creación del mundo es producto de nuestra mente. No puede cambiar sin modificar nuestra forma de pensar."
}
```
````

Sí es el JSON… pero envuelto en esas comillas, como en un chat. Y `json.loads` no lo entiende:

```text
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```

Lo traicionero: con otro prompt nos salió bien 99 de 100 veces. Te confías… y un día truena.

El arreglo, en dos partes:

```python
datos = {"model": MODELO, "prompt": prompt, "stream": False,
         "format": "json",                  # ¡solo JSON, sin adornos!
         "options": {"temperature": 0}}
respuesta = requests.post(URL, json=datos, timeout=300)
try:
    resultado = json.loads(respuesta.json()["response"])
except json.JSONDecodeError:
    resultado = {}                          # si aun así contesta mal, no truena
temas.append(resultado.get("tema", "?"))
```

1. `"format": "json"`: Ollama obliga a la IA a contestar puro JSON.
2. `try/except` y `.get(..., "?")`: si aun así contesta mal (o le falta una llave), tu programa no truena.

```text
> python clasificar.py
1/100 vida
2/100 vida
...
100/100 libros
tema
vida       32
amor       24
libros     18
humor      15
amistad     6
vita        1
física      1
viaje       1
lucidez     1
verdad      1
```

¡Las 100 frases en `frases_clasificadas.xlsx`, con su tema y su resumen! (En nuestra PC, con tarjeta de video, tardó
4 minutos y medio; en una sin tarjeta de video tarda más.)

Pero mira el final del conteo: **5 temas que no estaban en la lista**. Le pediste cinco temas y aun así inventó
otros. La IA no siempre obedece: **revisa lo que te da**. Por ejemplo:

```python
fuera = frases[~frases["tema"].isin(["amor", "vida", "humor", "amistad", "libros"])]
print(fuera)
```

## Errores comunes

| Error | Solución |
| --- | --- |
| `json.decoder.JSONDecodeError` | La IA no contestó JSON limpio. Agrega `"format": "json"` a `datos` y el `try/except` |
| `KeyError: 'tema'` | La IA contestó JSON pero con otras llaves (por ejemplo `"categoria"`). Usa `resultado.get("tema", "?")` y di en el prompt cómo se llaman las llaves |
| `FileNotFoundError: ... 'frases.xlsx'` | Corre el programa desde esta carpeta, donde está `frases.xlsx` |
| `ImportError: Missing optional dependency 'openpyxl'` | `pip install openpyxl` (Pandas lo usa para leer y escribir Excel) |
| `PermissionError` al guardar el Excel | Lo tienes abierto en Excel: ciérralo y vuelve a correr |
| Tarda muchísimo | Son 100 preguntas: es normal que tarde unos minutos. Para probar, usa `frases.head(5)` |
| Te sale otro tema o temas raros | Es normal: la IA no contesta igual dos veces. Por eso, `temperature` 0 y **revisar** |
