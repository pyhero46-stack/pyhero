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
    """Misión: la #1 del ranking sale de dorado (mira mision_inicio.html)."""
    return render_template("mision_inicio.html", tiendas=leer_tiendas())


@app.route("/tienda/<clave>")
def tienda(clave):
    """Misión: la página de cada tienda ahora enseña sus clientes."""
    conexion = sqlite3.connect(BASE)
    cursor = conexion.cursor()
    cursor.execute("SELECT nombre, ciudad, ventas, clientes FROM sucursales WHERE nombre = ?",
                   ("Tienda PyHero " + clave,))
    fila = cursor.fetchone()
    conexion.close()
    if fila is None:  # esa tienda no existe
        return render_template("no_existe.html", clave=clave), 404
    nombre, ciudad, ventas, clientes = fila
    return render_template("mision_tienda.html", nombre=nombre, ciudad=ciudad, ventas=ventas,
                           clientes=clientes)


app.run(debug=True)
