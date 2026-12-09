# Misión resuelta: tus pesos en dólares Y en euros (una pregunta a la API por cada moneda).

import requests

URL = "https://api.frankfurter.app/latest"  # gratis y sin clave (datos del Banco Central Europeo)

try:
    pesos = float(input("¿Cuántos pesos quieres cambiar?: "))
    for moneda in ["USD", "EUR"]:
        datos = requests.get(URL, params={"from": moneda, "to": "MXN"}, timeout=10).json()
        precio = datos["rates"]["MXN"]  # cuántos pesos vale 1 dólar (o 1 euro)
        print(f"1 {moneda} = ${precio} pesos  →  ${pesos:,.2f} pesos = {pesos / precio:,.2f} {moneda}")
except requests.exceptions.RequestException:
    print("No hay conexión con la API: revisa tu internet")
except ValueError:
    print("Eso no es un número")
