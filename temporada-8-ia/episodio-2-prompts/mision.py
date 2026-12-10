# Misión del Episodio 2: ¿cada frase es positiva o negativa? Una columna nueva: "sentimiento".

import json
import pandas as pd
import requests

URL = "http://localhost:11434/api/generate"
MODELO = "qwen2.5:3b"

frases = pd.read_excel("frases.xlsx")
sentimientos = []

for i, frase in enumerate(frases["frase"], start=1):
    prompt = ("Eres un experto en frases célebres. ¿Esta frase es positiva o negativa? "
              f"Dame la respuesta en JSON con la llave sentimiento (positiva o negativa).\nFrase: {frase}")
    datos = {"model": MODELO, "prompt": prompt, "stream": False,
             "format": "json", "options": {"temperature": 0}}
    respuesta = requests.post(URL, json=datos, timeout=300)
    try:
        resultado = json.loads(respuesta.json()["response"])
    except json.JSONDecodeError:
        resultado = {}
    sentimientos.append(resultado.get("sentimiento", "?"))
    print(f"{i}/{len(frases)} {sentimientos[-1]}")

frases["sentimiento"] = sentimientos
frases.to_excel("frases_sentimiento.xlsx", index=False)
print(frases["sentimiento"].value_counts())
