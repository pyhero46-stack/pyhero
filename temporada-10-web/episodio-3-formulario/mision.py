import sqlite3

from flask import Flask, redirect, render_template, request, url_for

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


@app.route("/vender", methods=["GET", "POST"])
def vender():
    """GET: enseña el formulario. POST: registra la venta que mandaste."""
    if request.method == "POST":
        tienda = request.form["tienda"]
        texto = request.form["venta"]
        if not texto.isdigit() or int(texto) <= 0:  # "mil", "-5", "0"... no son ventas
            error = f'"{texto}" no es una venta: escribe un número mayor que 0'
            return render_template("mision_vender.html", tiendas=leer_tiendas(), error=error), 400
        venta = int(texto)
        conexion = sqlite3.connect(BASE)
        conexion.execute("UPDATE sucursales SET ventas = ventas + ? WHERE nombre = ?", (venta, tienda))
        conexion.commit()
        conexion.close()
        print(f"Venta registrada: {tienda} +${venta:,}")
        return redirect(url_for("inicio"))  # al ranking: así F5 ya no repite la venta
    return render_template("mision_vender.html", tiendas=leer_tiendas())


app.run(debug=True)
