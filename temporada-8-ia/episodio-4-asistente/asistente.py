import re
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


pregunta = input("Pregúntale al Centro de Mando: ")
sql = escribir_sql(pregunta)
print("La IA escribió:")
print(sql)

if not sql.upper().startswith("SELECT"):  # candado 1: solo se vale LEER
    print(f"¡Alto! La IA quiso hacer un {sql.split()[0].upper()}: solo se permiten consultas SELECT.")
else:
    conexion = sqlite3.connect("file:pyhero.db?mode=ro", uri=True)  # candado 2: la base, en SOLO LECTURA
    filas = conexion.execute(sql).fetchall()
    conexion.close()
    print("Python sacó:", filas)
    explicacion = preguntar_ia(f"La pregunta fue: {pregunta}\nEl resultado de la base es: {filas}\n"
                               "Explícalo en una frase, en español, sin cambiar los números.")
    print("La IA explica:", explicacion)
