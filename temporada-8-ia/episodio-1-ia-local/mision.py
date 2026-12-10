# Misión del Episodio 1: pregúntale a tu IA cuál tienda tiene MÁS CLIENTES… y compruébalo con Python.

import sqlite3
import requests

URL = "http://localhost:11434/api/generate"
MODELO = "qwen2.5:3b"

conexion = sqlite3.connect("pyhero.db")
cursor = conexion.cursor()
cursor.execute("SELECT nombre, ciudad, clientes FROM sucursales")
tabla = ""
for nombre, ciudad, clientes in cursor.fetchall():
    tabla += f"{nombre}, {ciudad}, {clientes}\n"

pregunta = (f"Usa SOLO estos datos de mis tiendas (nombre, ciudad, clientes):\n{tabla}\n"
            "¿Cuál tienda tiene más clientes? Contesta en una frase.")
datos = {"model": MODELO, "prompt": pregunta, "stream": False}

for intento in range(1, 4):  # tres veces la misma pregunta
    respuesta = requests.post(URL, json=datos, timeout=300)
    print(f"IA, intento {intento}: {respuesta.json()['response']}")

# Ahora tú: la respuesta de verdad, con SQL
cursor.execute("SELECT nombre, clientes FROM sucursales ORDER BY clientes DESC LIMIT 1")
nombre, clientes = cursor.fetchone()
print(f"Python dice: {nombre}, con {clientes} clientes")
conexion.close()
