# Misión resuelta: el clima del día, por correo (junta el Episodio 1 y el 4).
# Antes, en OTRA terminal:  python -m aiosmtpd -n -l localhost:1025

import smtplib
from email.message import EmailMessage

import requests

CIUDAD = "Ciudad de México"
URL = "https://api.open-meteo.com/v1/forecast"  # gratis y sin clave
params = {"latitude": 19.43, "longitude": -99.13, "current": "temperature_2m,wind_speed_10m", "timezone": "auto"}

try:
    actual = requests.get(URL, params=params, timeout=10).json()["current"]
except requests.exceptions.RequestException:
    print("No hay conexión con la API: revisa tu internet y vuelve a intentar")
    exit()

texto = (f"Clima en {CIUDAD} ({actual['time']})\n"
         f"Temperatura: {actual['temperature_2m']} °C\n"
         f"Viento: {actual['wind_speed_10m']} km/h")

mensaje = EmailMessage()
mensaje["Subject"] = "El clima de hoy"
mensaje["From"] = "clima@example.com"
mensaje["To"] = "tu.correo@example.com"
mensaje.set_content(texto)

with smtplib.SMTP("localhost", 1025) as servidor:
    servidor.send_message(mensaje)
print(texto)
print("¡Correo enviado!")
