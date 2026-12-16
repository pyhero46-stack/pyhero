import sqlite3

from flask import Flask

BASE = "pyhero.db"

app = Flask(__name__)


@app.route("/")
def inicio():
    """La página de inicio: el ranking de las tiendas, y abajo un enlace a /acerca."""
    conexion = sqlite3.connect(BASE)
    cursor = conexion.cursor()
    cursor.execute("SELECT nombre, ventas FROM sucursales ORDER BY ventas DESC")
    pagina = "<h1>Centro de Mando PyHero</h1>"
    lugar = 1
    for nombre, ventas in cursor.fetchall():
        pagina += f"<p>{lugar}. {nombre}: ${ventas:,}</p>"
        lugar += 1
    conexion.close()
    pagina += '<p><a href="/acerca">Acerca de</a></p>'
    return pagina


@app.route("/acerca")
def acerca():
    """La misión: una página con tu nombre y lo que hace tu Centro de Mando."""
    pagina = "<h1>Acerca de</h1>"
    pagina += "<p>Hecho por: PyHero</p>"
    pagina += "<p>Mi Centro de Mando enseña el ranking de las 10 Tiendas PyHero.</p>"
    pagina += '<p><a href="/">Regresar al ranking</a></p>'
    return pagina


app.run(debug=True)
