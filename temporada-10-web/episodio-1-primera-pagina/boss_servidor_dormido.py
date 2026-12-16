import sqlite3

from flask import Flask

BASE = "pyhero.db"  # la misma base del Centro de Mando (Temporada 6): las 10 Tiendas PyHero

app = Flask(__name__)


@app.route("/")
def inicio():
    """La página de inicio: el ranking de las tiendas, de la que más vende a la que menos."""
    conexion = sqlite3.connect(BASE)
    cursor = conexion.cursor()
    cursor.execute("SELECT nombre, ventas FROM sucursales ORDER BY ventas DESC")
    pagina = "<h1>Centro de Mando PyHero</h1>"
    lugar = 1
    for nombre, ventas in cursor.fetchall():
        pagina += f"<p>{lugar}. {nombre}: ${ventas:,}</p>"
        lugar += 1
    conexion.close()
    return pagina


app.run()  # 😴 sin debug=True: no se entera cuando cambias el código
