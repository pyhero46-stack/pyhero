import re
import traceback
import requests

URL = "http://localhost:11434/api/generate"
MODELO = "qwen2.5:3b"


def probar():
    """Corre las 3 pruebas sobre lo que hay en segundo_mayor_ia.py. Regresa None si pasan, o el error."""
    espacio = {}
    with open("segundo_mayor_ia.py", encoding="utf-8") as archivo:
        exec(archivo.read(), espacio)  # carga la función que escribió la IA
    segundo_mayor = espacio["segundo_mayor"]
    try:
        assert segundo_mayor([1, 5, 3]) == 3
        assert segundo_mayor([5, 5, 3]) == 3
        assert segundo_mayor([7]) is None
        return None
    except Exception:
        return traceback.format_exc(limit=-1)


with open("segundo_mayor_ia.py", encoding="utf-8") as archivo:
    codigo = archivo.read()

error = probar()
print("Error:", error.strip().splitlines()[-1])

# Le pasas a la IA su código, las pruebas y el error
pedido = (f"Este código de Python tiene un error:\n{codigo}\n"
          "Debe pasar estas pruebas:\n"
          "assert segundo_mayor([1, 5, 3]) == 3\n"
          "assert segundo_mayor([5, 5, 3]) == 3\n"
          "assert segundo_mayor([7]) is None\n"
          f"El error es:\n{error}\nCorrígelo. Solo el código.")
datos = {"model": MODELO, "prompt": pedido, "stream": False, "options": {"temperature": 0}}
respuesta = requests.post(URL, json=datos, timeout=300).json()["response"]
bloque = re.search(r"```(?:python)?\n(.*?)```", respuesta, re.DOTALL)
nuevo = bloque.group(1) if bloque else respuesta

with open("segundo_mayor_ia.py", "w", encoding="utf-8") as archivo:
    archivo.write(nuevo)
print("\nLa IA lo corrigió así:\n")
print(nuevo)

error = probar()
if error:
    print("¡Sigue fallando!", error.strip().splitlines()[-1])
else:
    print("¡Ahora sí pasó las 3 pruebas!")
