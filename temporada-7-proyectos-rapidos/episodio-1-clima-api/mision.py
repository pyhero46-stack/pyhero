# Misión resuelta: el clima en cada una de las 10 Tiendas PyHero (sus coordenadas vienen de la base de la T4).

import sqlite3

import requests

URL = "https://api.open-meteo.com/v1/forecast"  # gratis y sin clave

conexion = sqlite3.connect("pyhero.db")
cursor = conexion.cursor()
cursor.execute("SELECT nombre, lat, lon FROM sucursales")
tiendas = cursor.fetchall()
conexion.close()

for nombre, lat, lon in tiendas:
    params = {"latitude": lat, "longitude": lon, "current": "temperature_2m", "timezone": "auto"}
    try:
        datos = requests.get(URL, params=params, timeout=10).json()
        print(f"{nombre}: {datos['current']['temperature_2m']} °C")
    except requests.exceptions.RequestException:
        print(f"{nombre}: sin conexión")
