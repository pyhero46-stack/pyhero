import requests

URL = "http://localhost:11434/api/generate"
MODELO = "qwen2.5:3b"

# Un error REAL del curso: el Usuario Travieso de la Temporada 6
error = '''Traceback (most recent call last):
  File "boss_usuario_travieso.py", line 40, in registrar
    venta = int(input("¿Cuánto vendió?: "))
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: invalid literal for int() with base 10: 'mil\''''

pedido = ("Soy principiante en Python. Explícame este error en español, en dos frases, "
          f"y dime cómo arreglarlo:\n{error}")

datos = {"model": MODELO, "prompt": pedido, "stream": False, "options": {"temperature": 0}}
respuesta = requests.post(URL, json=datos, timeout=300)
print(respuesta.json()["response"])
