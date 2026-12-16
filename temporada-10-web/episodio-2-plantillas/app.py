import sqlite3

from flask import Flask, render_template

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
    return render_template("inicio.html", tiendas=leer_tiendas())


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


app.run(debug=True)
