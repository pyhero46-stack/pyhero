# Misión del Episodio 3: pídele a tu IA una función y escríbele 3 assert antes de usarla.

import re
import requests

URL = "http://localhost:11434/api/generate"
MODELO = "qwen2.5:3b"

pedido = ("Escribe una función de Python es_palindromo(texto) que regrese True si el texto se lee igual "
          "al derecho y al revés, sin importar mayúsculas ni espacios. Solo el código.")
datos = {"model": MODELO, "prompt": pedido, "stream": False, "options": {"temperature": 0}}
respuesta = requests.post(URL, json=datos, timeout=300).json()["response"]
bloque = re.search(r"```(?:python)?\n(.*?)```", respuesta, re.DOTALL)
codigo = bloque.group(1) if bloque else respuesta
print(codigo)

espacio = {}
exec(codigo, espacio)  # carga la función que escribió la IA
es_palindromo = espacio["es_palindromo"]

assert es_palindromo("oso") is True
assert es_palindromo("Anita lava la tina") is True
assert es_palindromo("python") is False
print("¡La función pasó las 3 pruebas!")
