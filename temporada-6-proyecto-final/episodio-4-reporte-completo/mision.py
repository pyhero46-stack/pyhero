# Misión resuelta: una opción 6, Descanso, que abre tu juego de la Temporada 5 (juego.py y sus archivos).

import os
import sqlite3
import subprocess
import sys
import webbrowser
from datetime import datetime

import folium
import matplotlib.pyplot as plt
import pandas as pd

BASE = "pyhero.db"  # la base del Boss de la Temporada 4: las 10 Tiendas PyHero


def mostrar_menu():
    print()
    print("=== CENTRO DE MANDO PYHERO ===")
    print("1. Ranking de tiendas")
    print("2. Registrar una venta")
    print("3. Gráfica de ventas")
    print("4. Mapa de tiendas")
    print("5. Reporte completo")
    print("6. Descanso: ¡a jugar!")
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



def descanso():
    """Abre tu juego de la Temporada 5. El menú espera hasta que lo cierres."""
    print("¡A jugar! Cierra el juego para volver al menú")
    subprocess.run([sys.executable, "juego.py"])  # sys.executable: el mismo Python con el que corre el menú
    print("¡De vuelta al Centro de Mando!")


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
    elif opcion == "6":
        descanso()
    elif opcion == "0":
        print("¡Hasta luego, PyHero!")
        corriendo = False
    else:
        print("Esa opción no existe")
