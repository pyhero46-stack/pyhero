# El Boss: la IA que Inventa. Le pasas TUS datos… y te contesta muy segura. ¿Le atinó? Compáralo con tu base.

import sqlite3
import requests

URL = "http://localhost:11434/api/generate"  # tu IA, en TU computadora
MODELO = "qwen2.5:3b"

# Los datos REALES, de tu base
conexion = sqlite3.connect("pyhero.db")
cursor = conexion.cursor()
cursor.execute("SELECT nombre, ciudad, ventas FROM sucursales")
tabla = ""
for nombre, ciudad, ventas in cursor.fetchall():
    tabla += f"{nombre}, {ciudad}, {ventas}\n"
conexion.close()

pregunta = (f"Usa SOLO estos datos de mis tiendas (nombre, ciudad, ventas):\n{tabla}\n"
            "¿Cuál tienda vendió más y en qué ciudad está? Contesta en una frase.")
datos = {"model": MODELO, "prompt": pregunta, "stream": False}

respuesta = requests.post(URL, json=datos, timeout=300)
print(respuesta.json()["response"])  # ¿seguro?
