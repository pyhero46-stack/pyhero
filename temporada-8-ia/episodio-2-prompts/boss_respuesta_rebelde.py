# El Boss: la Respuesta Rebelde. Le pides JSON con palabras… y contesta como se le da la gana.

import json
import pandas as pd
import requests

URL = "http://localhost:11434/api/generate"
MODELO = "qwen2.5:3b"
TEMAS = "amor, vida, humor, amistad, libros"

frases = pd.read_excel("frases.xlsx")  # las 100 frases de la Temporada 7
temas, resumenes = [], []

for i, frase in enumerate(frases["frase"], start=1):
    prompt = (f"Eres un bibliotecario que ordena frases célebres. Clasifica esta frase en uno de estos temas: {TEMAS}, "
              f"y resúmela en español. Dame la respuesta en JSON con las llaves tema y resumen.\nFrase: {frase}")
    datos = {"model": MODELO, "prompt": prompt, "stream": False,
             "options": {"temperature": 0}}     # siempre la misma respuesta
    respuesta = requests.post(URL, json=datos, timeout=300)
    resultado = json.loads(respuesta.json()["response"])  # ¡aquí truena!
    temas.append(resultado["tema"])
    resumenes.append(resultado["resumen"])
    print(f"{i}/{len(frases)} {temas[-1]}")
