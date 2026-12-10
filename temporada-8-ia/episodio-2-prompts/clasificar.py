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
             "format": "json",                  # ¡solo JSON, sin adornos!
             "options": {"temperature": 0}}     # siempre la misma respuesta
    respuesta = requests.post(URL, json=datos, timeout=300)
    try:
        resultado = json.loads(respuesta.json()["response"])
    except json.JSONDecodeError:
        resultado = {}                          # si aun así contesta mal, no truena
    temas.append(resultado.get("tema", "?"))
    resumenes.append(resultado.get("resumen", "?"))
    print(f"{i}/{len(frases)} {temas[-1]}")

frases["tema"] = temas
frases["resumen"] = resumenes
frases.to_excel("frases_clasificadas.xlsx", index=False)
print(frases["tema"].value_counts())
