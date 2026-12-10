import requests

URL = "http://localhost:11434/api/generate"
MODELO = "qwen2.5:3b"

frase = "The world as we have created it is a process of our thinking. It cannot be changed without changing our thinking."

# Un prompt vago: la IA contesta lo que se le ocurre
vago = f"¿De qué trata esta frase? {frase}"

# Un buen prompt: rol + datos + formato
bueno = (
    "Eres un bibliotecario que ordena frases célebres.\n"                       # el rol
    f"Frase: {frase}\n"                                                         # los datos
    "Clasifícala en UNO de estos temas: amor, vida, humor, amistad, libros.\n"
    "Contesta SOLO con el tema, en minúsculas."                                 # el formato
)

for nombre, prompt in [("VAGO", vago), ("BUENO", bueno)]:
    datos = {"model": MODELO, "prompt": prompt, "stream": False}
    respuesta = requests.post(URL, json=datos, timeout=300)
    print(f"--- Prompt {nombre}:")
    print(respuesta.json()["response"])
