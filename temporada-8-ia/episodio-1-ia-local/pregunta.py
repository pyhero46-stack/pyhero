import requests

URL = "http://localhost:11434/api/generate"  # tu IA, en TU computadora
MODELO = "qwen2.5:3b"

pregunta = input("Pregúntale a tu IA: ")
datos = {
    "model": MODELO,
    "prompt": pregunta,
    "stream": False,  # la respuesta completa, de un jalón
}

respuesta = requests.post(URL, json=datos, timeout=300)  # la primera vez tarda: carga el modelo
print(respuesta.json()["response"])
