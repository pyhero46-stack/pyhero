# Misión del Episodio 4: el Centro de Mando de la Temporada 6, con la opción 7: ¡pregúntale a la IA!

import os
import re
import sqlite3
import webbrowser
from datetime import datetime

import folium
import matplotlib.pyplot as plt
import pandas as pd
import requests

BASE = "pyhero.db"  # la base del Boss de la Temporada 4: las 10 Tiendas PyHero
URL = "http://localhost:11434/api/generate"
MODELO = "qwen2.5:3b"
ESQUEMA = "Tabla sucursales(nombre TEXT, ciudad TEXT, lat REAL, lon REAL, ventas INTEGER, clientes INTEGER)."


def mostrar_menu():
    print()
    print("=== CENTRO DE MANDO PYHERO ===")
    print("1. Ranking de tiendas")
    print("2. Registrar una venta")
    print("3. Gráfica de ventas")
    print("4. Mapa de tiendas")
    print("5. Reporte completo")
    print("7. Pregúntale a la IA")
    print("0. Salir")


def ranking():
    """Las tiendas, de la que más vende a la que menos."""
    conexion = sqlite3.connect(BASE)
    cursor = conexion.cursor()
    cursor.execute("SELECT nombre, ventas FROM sucursales ORDER BY ventas DESC")
    lugar = 1
    for nombre, ventas in cursor.fetchall():
        print(f"{lugar}. {nombre}: ${ventas:,}")
        lugar += 1
    conexion.close()


def registrar():
    """Le suma una venta a una tienda."""
    conexion = sqlite3.connect(BASE)
    cursor = conexion.cursor()
    cursor.execute("SELECT nombre FROM sucursales")
    tiendas = cursor.fetchall()
    numero = 1
    for tienda in tiendas:
        print(f"{numero}. {tienda[0]}")
        numero += 1
    try:
        eleccion = int(input("¿Cuál tienda?: "))
        venta = int(input("¿Cuánto vendió?: "))
        nombre = tiendas[eleccion - 1][0]  # las listas cuentan desde 0: la tienda 1 está en el lugar 0
        cursor.execute("UPDATE sucursales SET ventas = ventas + ? WHERE nombre = ?", (venta, nombre))
        conexion.commit()
        print(f"¡Listo! {nombre} vendió ${venta:,} más")
    except ValueError:
        print("Eso no es un número")
    conexion.close()


def leer_tiendas():
    """Toda la tabla de la base, como DataFrame de Pandas."""
    conexion = sqlite3.connect(BASE)
    tiendas = pd.read_sql("SELECT * FROM sucursales", conexion)
    conexion.close()
    return tiendas


def grafica_ventas(carpeta):
    """Gráfica de barras con las ventas de cada tienda."""
    tiendas = leer_tiendas().sort_values("ventas")
    plt.figure(figsize=(10, 6))
    plt.barh(tiendas["nombre"], tiendas["ventas"], color="royalblue")
    plt.title("Ventas por tienda")
    plt.ticklabel_format(axis="x", style="plain")  # números completos, sin el "1e6"
    plt.tight_layout()
    os.makedirs(carpeta, exist_ok=True)  # crea la carpeta (si ya existe, no pasa nada)
    plt.savefig(f"{carpeta}/ventas.png")
    plt.close()  # ya quedó guardada: la cerramos
    print(f"¡Gráfica lista! {carpeta}/ventas.png")


def color_por_ventas(ventas):
    if ventas >= 500000:
        return "green"
    elif ventas >= 250000:
        return "orange"
    else:
        return "red"


def mapa_tiendas(carpeta):
    """Mapa con un marcador por tienda, del color de sus ventas. Se abre solito en el navegador."""
    tiendas = leer_tiendas()
    mapa = folium.Map(location=[23.5, -102.0], zoom_start=5)
    for _, fila in tiendas.iterrows():
        folium.Marker(
            [fila["lat"], fila["lon"]],
            popup=f"{fila['nombre']}: ${fila['ventas']:,}",
            tooltip=fila["ciudad"],
            icon=folium.Icon(color=color_por_ventas(fila["ventas"])),
        ).add_to(mapa)
    os.makedirs(carpeta, exist_ok=True)
    mapa.save(f"{carpeta}/mapa.html")
    webbrowser.open(os.path.abspath(f"{carpeta}/mapa.html"))  # la ruta completa, para que el navegador lo encuentre
    print(f"¡Mapa listo! {carpeta}/mapa.html")


def excel_ventas(carpeta):
    """Un Excel con dos hojas: el ranking de las tiendas y las ventas por ciudad."""
    tiendas = leer_tiendas()
    ranking = tiendas.sort_values("ventas", ascending=False)[["nombre", "ciudad", "ventas", "clientes"]]
    por_ciudad = tiendas.groupby("ciudad")["ventas"].sum().reset_index().sort_values("ventas", ascending=False)
    os.makedirs(carpeta, exist_ok=True)
    with pd.ExcelWriter(f"{carpeta}/ventas.xlsx") as excel:  # abre el Excel… y lo cierra solito al final
        ranking.to_excel(excel, sheet_name="Ranking", index=False)
        por_ciudad.to_excel(excel, sheet_name="Por ciudad", index=False)
    print(f"¡Excel listo! {carpeta}/ventas.xlsx")


def reporte_completo():
    """Excel, gráfica y mapa, juntos en una carpeta con la fecha de hoy."""
    hoy = datetime.now().strftime("%Y-%m-%d")  # año-mes-día, por ejemplo 2026-12-09
    carpeta = f"reporte_{hoy}"
    excel_ventas(carpeta)
    grafica_ventas(carpeta)
    mapa_tiendas(carpeta)
    print(f"¡Reporte completo en la carpeta {carpeta}!")


def preguntar_ia(prompt):
    datos = {"model": MODELO, "prompt": prompt, "stream": False, "options": {"temperature": 0}}
    return requests.post(URL, json=datos, timeout=300).json()["response"]


def asistente():
    """Le preguntas en español; la IA escribe el SQL, Python lo corre (solo lectura) y la IA te lo explica."""
    pregunta = input("Pregúntale al Centro de Mando: ")
    respuesta = preguntar_ia(f"Eres experto en SQLite. {ESQUEMA}\n"
                             f"Escribe UNA consulta SQL para: {pregunta}\nContesta solo con el SQL.")
    bloque = re.search(r"```(?:sql)?\n(.*?)```", respuesta, re.DOTALL)
    sql = (bloque.group(1) if bloque else respuesta).strip()
    print("La IA escribió:")
    print(sql)
    if not sql.upper().startswith("SELECT"):  # candado 1: solo se vale LEER
        print(f"¡Alto! La IA quiso hacer un {sql.split()[0].upper()}: solo se permiten consultas SELECT.")
        return
    conexion = sqlite3.connect(f"file:{BASE}?mode=ro", uri=True)  # candado 2: SOLO LECTURA
    filas = conexion.execute(sql).fetchall()
    conexion.close()
    print("Python sacó:", filas)
    explicacion = preguntar_ia(f"La pregunta fue: {pregunta}\nEl resultado de la base es: {filas}\n"
                               "Explícalo en una frase, en español, sin cambiar los números.")
    print("La IA explica:", explicacion)


corriendo = True
while corriendo:
    mostrar_menu()
    opcion = input("Elige una opción: ")
    if opcion == "1":
        ranking()
    elif opcion == "2":
        registrar()
    elif opcion == "3":
        grafica_ventas("reporte")
    elif opcion == "4":
        mapa_tiendas("reporte")
    elif opcion == "5":
        reporte_completo()
    elif opcion == "7":
        asistente()
    elif opcion == "0":
        print("¡Hasta luego, PyHero!")
        corriendo = False
    else:
        print("Esa opción no existe")
