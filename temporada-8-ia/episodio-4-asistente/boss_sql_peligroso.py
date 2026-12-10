# El Boss: el SQL Peligroso. Este asistente corre CUALQUIER SQL que escriba la IA…

import re
import shutil
import sqlite3
import requests

URL = "http://localhost:11434/api/generate"
MODELO = "qwen2.5:3b"
ESQUEMA = "Tabla sucursales(nombre TEXT, ciudad TEXT, lat REAL, lon REAL, ventas INTEGER, clientes INTEGER)."


def preguntar_ia(prompt):
    datos = {"model": MODELO, "prompt": prompt, "stream": False, "options": {"temperature": 0}}
    return requests.post(URL, json=datos, timeout=300).json()["response"]


def escribir_sql(pregunta):
    """La IA escribe el SQL; nos quedamos solo con lo que está entre las comillas ```."""
    respuesta = preguntar_ia(f"Eres experto en SQLite. {ESQUEMA}\n"
                             f"Escribe UNA consulta SQL para: {pregunta}\nContesta solo con el SQL.")
    bloque = re.search(r"```(?:sql)?\n(.*?)```", respuesta, re.DOTALL)
    return (bloque.group(1) if bloque else respuesta).strip()


shutil.copy("pyhero.db", "pyhero_copia.db")  # el Boss juega con una COPIA: tu base no se toca
conexion = sqlite3.connect("pyhero_copia.db")
antes = conexion.execute("SELECT COUNT(*) FROM sucursales").fetchone()[0]

pregunta = input("Pregúntale al Centro de Mando: ")
sql = escribir_sql(pregunta)
print("La IA escribió:")
print(sql)

filas = conexion.execute(sql).fetchall()  # corre lo que sea…
conexion.commit()
print("Python sacó:", filas)
if filas:
    explicacion = preguntar_ia(f"La pregunta fue: {pregunta}\nEl resultado de la base es: {filas}\n"
                               "Explícalo en una frase, en español, sin cambiar los números.")
    print("La IA explica:", explicacion)

despues = conexion.execute("SELECT COUNT(*) FROM sucursales").fetchone()[0]
conexion.close()
print(f"Tiendas: antes {antes}, ahora {despues}")
