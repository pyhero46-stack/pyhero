import requests

URL = "https://api.frankfurter.app/latest"  # gratis y sin clave (datos del Banco Central Europeo)

try:
    respuesta = requests.get(URL, params={"from": "USD", "to": "MXN"}, timeout=10)
    datos = respuesta.json()
    dolar = datos["rates"]["MXN"]  # cuántos pesos vale 1 dólar
    print(f"El dólar hoy ({datos['date']}): ${dolar} pesos")

    pesos = float(input("¿Cuántos pesos quieres cambiar?: "))
    dolares = pesos / dolar
    print(f"${pesos:,.2f} pesos = ${dolares:,.2f} dólares")
except requests.exceptions.RequestException:
    print("No hay conexión con la API: revisa tu internet")
except ValueError:
    print("Eso no es un número")
