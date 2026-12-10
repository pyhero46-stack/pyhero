import sqlite3
import requests

URL = "http://localhost:11434/api/generate"  # tu IA, en TU computadora
MODELO = "qwen2.5:3b"

# Las cuentas las hace Python: la tienda que más vendió, directo de tu base
conexion = sqlite3.connect("pyhero.db")
cursor = conexion.cursor()
cursor.execute("SELECT nombre, ciudad, ventas FROM sucursales ORDER BY ventas DESC LIMIT 1")
nombre, ciudad, ventas = cursor.fetchone()
conexion.close()

# Las palabras las pone la IA
pregunta = (f"Escribe un mensaje corto y alegre (dos frases) para felicitar al equipo de la {nombre}, "
            f"en {ciudad}, por ser la tienda que más vendió: ${ventas:,} pesos.")
datos = {"model": MODELO, "prompt": pregunta, "stream": False}

respuesta = requests.post(URL, json=datos, timeout=300)
print(f"La que más vendió: {nombre} ({ciudad}), ${ventas:,}")
print(respuesta.json()["response"])
