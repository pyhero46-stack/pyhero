import os
import sqlite3

import folium
import matplotlib
matplotlib.use("Agg")  # sin ventanas: en un servidor la gráfica solo se guarda como imagen
import matplotlib.pyplot as plt
import pandas as pd
from flask import Flask, redirect, render_template, request, send_file, url_for

BASE = "pyhero.db"

app = Flask(__name__)


def leer_tiendas():
    """Las tiendas, de la que más vende a la que menos: [(nombre, ventas), ...]"""
    conexion = sqlite3.connect(BASE)
    cursor = conexion.cursor()
    cursor.execute("SELECT nombre, ventas FROM sucursales ORDER BY ventas DESC")
    tiendas = cursor.fetchall()
    conexion.close()
    return tiendas


@app.route("/")
def inicio():
    return render_template("mision_inicio.html", tiendas=leer_tiendas())


@app.route("/tienda/<clave>")
def tienda(clave):
    """La página de una tienda: /tienda/Centro, /tienda/León…"""
    conexion = sqlite3.connect(BASE)
    cursor = conexion.cursor()
    cursor.execute("SELECT nombre, ciudad, ventas FROM sucursales WHERE nombre = ?", ("Tienda PyHero " + clave,))
    fila = cursor.fetchone()
    conexion.close()
    if fila is None:  # esa tienda no existe
        return render_template("no_existe.html", clave=clave), 404
    nombre, ciudad, ventas = fila
    return render_template("tienda.html", nombre=nombre, ciudad=ciudad, ventas=ventas)


@app.route("/vender", methods=["GET", "POST"])
def vender():
    """GET: enseña el formulario. POST: registra la venta que mandaste."""
    if request.method == "POST":
        tienda = request.form["tienda"]
        venta = int(request.form["venta"])
        conexion = sqlite3.connect(BASE)
        conexion.execute("UPDATE sucursales SET ventas = ventas + ? WHERE nombre = ?", (venta, tienda))
        conexion.commit()
        conexion.close()
        print(f"Venta registrada: {tienda} +${venta:,}")
        return redirect(url_for("inicio"))  # al ranking: así F5 ya no repite la venta
    return render_template("vender.html", tiendas=leer_tiendas())


@app.route("/grafica")
def grafica():
    """La gráfica de barras de la T6, guardada en static/ para que la página la enseñe."""
    conexion = sqlite3.connect(BASE)
    tiendas = pd.read_sql("SELECT nombre, ventas FROM sucursales ORDER BY ventas", conexion)
    conexion.close()
    plt.figure(figsize=(9, 5))
    plt.barh(tiendas["nombre"], tiendas["ventas"], color="royalblue")
    plt.title("Ventas por tienda")
    plt.ticklabel_format(axis="x", style="plain")  # números completos, sin el "1e6"
    plt.tight_layout()
    plt.savefig("static/grafica.png")
    plt.close()
    return render_template("grafica.html")


def color_por_ventas(ventas):
    if ventas >= 500000:
        return "green"
    elif ventas >= 250000:
        return "orange"
    else:
        return "red"


@app.route("/mapa")
def mapa():
    """El mapa de Folium de la T6, con un marcador por tienda: la página ES el mapa."""
    conexion = sqlite3.connect(BASE)
    tiendas = pd.read_sql("SELECT * FROM sucursales", conexion)
    conexion.close()
    mapa = folium.Map(location=[23.5, -102.0], zoom_start=5)
    for _, fila in tiendas.iterrows():
        folium.Marker(
            [fila["lat"], fila["lon"]],
            popup=f"{fila['nombre']}: ${fila['ventas']:,}",
            tooltip=fila["ciudad"],
            icon=folium.Icon(color=color_por_ventas(fila["ventas"])),
        ).add_to(mapa)
    return mapa.get_root().render()  # el HTML completo del mapa


@app.route("/buscar")
def buscar():
    """Buscador por ciudad: /buscar?ciudad=León"""
    ciudad = request.args.get("ciudad", "")  # lo que viene después del ? en la dirección
    conexion = sqlite3.connect(BASE)
    cursor = conexion.cursor()
    cursor.execute("SELECT nombre, ciudad, ventas FROM sucursales WHERE ciudad = ?", (ciudad,))
    tiendas = cursor.fetchall()
    conexion.close()
    return render_template("buscar.html", ciudad=ciudad, tiendas=tiendas)


@app.route("/excel")
def excel():
    """El reporte de Excel de la T6E4: Ranking y Por ciudad. El navegador lo descarga."""
    conexion = sqlite3.connect(BASE)
    tiendas = pd.read_sql("SELECT * FROM sucursales", conexion)
    conexion.close()
    ranking = tiendas.sort_values("ventas", ascending=False)[["nombre", "ciudad", "ventas", "clientes"]]
    por_ciudad = tiendas.groupby("ciudad", as_index=False)["ventas"].sum().sort_values("ventas", ascending=False)
    os.makedirs("reporte", exist_ok=True)
    with pd.ExcelWriter("reporte/ventas.xlsx") as archivo:
        ranking.to_excel(archivo, sheet_name="Ranking", index=False)
        por_ciudad.to_excel(archivo, sheet_name="Por ciudad", index=False)
    return send_file("reporte/ventas.xlsx", as_attachment=True)  # as_attachment: se descarga, no se abre


app.run(debug=True)
