# El Boss: el Internet Caído. Sin conexión, requests.get truena y el programa se cierra con un error larguísimo.

import requests

CIUDAD = "Ciudad de México"
URL = "https://api.open-meteo.com/v1/forecast"  # gratis y sin clave

params = {
    "latitude": 19.43,
    "longitude": -99.13,
    "current": "temperature_2m,wind_speed_10m",  # lo que le preguntas
    "timezone": "auto",  # la hora de esa ciudad
}

respuesta = requests.get(URL, params=params, timeout=10)  # ¡sin internet, aquí truena!
datos = respuesta.json()  # el JSON ya como diccionario de Python
actual = datos["current"]
print(f"Clima en {CIUDAD} ({actual['time']})")
print(f"Temperatura: {actual['temperature_2m']} °C")
print(f"Viento: {actual['wind_speed_10m']} km/h")
