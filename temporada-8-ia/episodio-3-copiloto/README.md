# Episodio 3: La IA como copiloto para programar

| Archivo | Qué hace |
| --- | --- |
| `copiloto.py` | Le pides a tu IA una función (`segundo_mayor`) y la guarda en `segundo_mayor_ia.py` |
| `segundo_mayor_ia.py` | La función TAL COMO la escribió la IA en nuestra corrida (¡con el bug del Boss!) |
| `explica_error.py` | Le pasas un error real del curso (el Usuario Travieso de la T6) y te lo explica |
| `pruebas.py` | El Boss: 3 `assert` a la función de la IA… y truena |
| `arreglar.py` | Le pasas el error a la IA para que lo corrija, y vuelve a correr las pruebas |
| `arreglo.py` | El arreglo bueno, escrito por nosotros, con sus 3 pruebas |
| `mision.py` | Misión resuelta: le pides `es_palindromo` y le escribes 3 `assert` |

Antes: Ollama prendido con el modelo `qwen2.5:3b` (mira el README de la temporada) y `pip install requests`.

⚠️ `copiloto.py` y `arreglar.py` **reescriben** `segundo_mayor_ia.py` con lo que conteste TU IA, que puede ser
distinto al nuestro. Si quieres volver a ver el Boss, vuelve a bajar el archivo del repo.

## Pídele una función

```python
pedido = ("Escribe una función de Python segundo_mayor(numeros) que regrese el segundo número más grande "
          "de una lista. Solo el código.")
datos = {"model": MODELO, "prompt": pedido, "stream": False, "options": {"temperature": 0}}
respuesta = requests.post(URL, json=datos, timeout=300).json()["response"]

# La IA contesta el código entre ```python y ```: nos quedamos solo con lo de adentro
bloque = re.search(r"```(?:python)?\n(.*?)```", respuesta, re.DOTALL)
codigo = bloque.group(1) if bloque else respuesta
```

`re` es el módulo de Python para buscar patrones en un texto. Ese patrón quiere decir: "lo que esté entre
```` ```python ```` y ```` ``` ````". Las comillas que en el Episodio 2 eran el Boss, aquí te sirven.

Lo que escribió la IA (en 3 segundos):

```python
def segundo_mayor(numeros):
    if len(numeros) < 2:
        return None  # No hay suficientes elementos para encontrar el segundo mayor
    mayores = [max(numeros)]
    for num in numeros:
        if num > mayores[0] and num != mayores[0]:
            mayores.append(num)
    return mayores[1] if mayores else None
```

Se ve bien, ¿no? Hasta trae un comentario.

## Que te explique un error

Le pasamos el `ValueError` del Usuario Travieso (Temporada 6) y contestó:

> El error ocurre porque intentas convertir la cadena 'mil' en un número entero con la función int(), lo cual no es
> posible porque 'mil' no es una representación válida de un número entero en base 10. Para arreglarlo, asegúrate de
> que la entrada sea una cadena numérica válida antes de convertirla a entero, por ejemplo, utilizando la función
> input() de manera correcta.

La explicación, perfecta. El arreglo ("usar input() de manera correcta"), no sirve de nada. Tú ya sabes cómo: con
`try/except ValueError`, como en la Temporada 6.

💡 Si usas VS Code, la extensión [Continue](https://www.continue.dev) conecta a tu IA de Ollama con el editor:
le preguntas sin salir de tu código.

## 👾 El Boss: el Código que Parece Bueno

¿Cómo sabes si una función de verdad funciona? **Con pruebas.** `assert` revisa que algo sea cierto; si no lo es,
truena:

```python
assert segundo_mayor([1, 5, 3]) == 3      # el caso normal
assert segundo_mayor([5, 5, 3]) == 3      # con repetidos
assert segundo_mayor([7]) is None         # con uno solo no hay segundo
```

```text
> python pruebas.py
Traceback (most recent call last):
  File "pruebas.py", line 5, in <module>
    assert segundo_mayor([1, 5, 3]) == 3      # el caso normal
           ^^^^^^^^^^^^^^^^^^^^^^^^
IndexError: list index out of range
```

¡Truena en el caso más normal! Le pasamos el error a la IA para que lo corrigiera (`arreglar.py`) y esto hizo:

```python
    if len(mayores) > 1:
        return mayores[1]
    return None
```

```text
¡Sigue fallando! AssertionError
```

Ya no truena… pero regresa `None`. **Escondió el error.** Y la prueba lo cachó.

El arreglo bueno lo escribimos nosotros:

```python
def segundo_mayor(numeros):
    distintos = sorted(set(numeros), reverse=True)  # sin repetidos, de mayor a menor
    if len(distintos) < 2:
        return None                                 # no hay segundo
    return distintos[1]
```

```text
> python arreglo.py
¡La función pasó las 3 pruebas!
```

El copiloto te ayuda muchísimo… pero el piloto eres tú: **prueba todo lo que te dé, antes de usarlo.**

## Errores comunes

| Error | Solución |
| --- | --- |
| `AssertionError` | Una prueba no se cumplió: la función da otro resultado. Imprime lo que regresa (`print(segundo_mayor([1, 5, 3]))`) para ver qué da |
| `ModuleNotFoundError: No module named 'segundo_mayor_ia'` | Corre primero `copiloto.py` (o baja `segundo_mayor_ia.py` del repo) y corre todo desde esta carpeta |
| `SyntaxError` al cargar el código de la IA | La IA contestó algo que no es código (o código incompleto). Vuelve a correr, o pídele "Solo el código" |
| `KeyError: 'segundo_mayor'` | La IA le puso otro nombre a la función. Dile en el pedido cómo se tiene que llamar |
| A ti te escribe otra función | Es normal: la IA no contesta igual. Lo importante no cambia: **pruébala con assert** |
