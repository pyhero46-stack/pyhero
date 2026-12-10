import re
import requests

URL = "http://localhost:11434/api/generate"
MODELO = "qwen2.5:3b"

pedido = ("Escribe una función de Python segundo_mayor(numeros) que regrese el segundo número más grande "
          "de una lista. Solo el código.")

datos = {"model": MODELO, "prompt": pedido, "stream": False, "options": {"temperature": 0}}
respuesta = requests.post(URL, json=datos, timeout=300).json()["response"]

# La IA contesta el código entre ```python y ```: nos quedamos solo con lo de adentro
bloque = re.search(r"```(?:python)?\n(.*?)```", respuesta, re.DOTALL)
codigo = bloque.group(1) if bloque else respuesta

with open("segundo_mayor_ia.py", "w", encoding="utf-8") as archivo:
    archivo.write(codigo)

print("La IA escribió segundo_mayor_ia.py:\n")
print(codigo)
