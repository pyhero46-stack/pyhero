import requests

URL = "http://localhost:11434/api/generate"
MODELO = "qwen2.5:3b"

prompt = "Inventa un nombre para una tienda de videojuegos. Contesta solo con el nombre."

for temperatura in [0, 1.5]:  # 0 = siempre lo mismo; más alto = más creativa
    for vez in range(3):
        datos = {"model": MODELO, "prompt": prompt, "stream": False,
                 "options": {"temperature": temperatura}}
        respuesta = requests.post(URL, json=datos, timeout=300)
        print(f"temperature {temperatura}: {respuesta.json()['response']}")
