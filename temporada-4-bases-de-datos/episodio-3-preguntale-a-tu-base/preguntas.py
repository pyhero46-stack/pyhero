import sqlite3

conexion = sqlite3.connect("tiendas.db")  # la del Episodio 2: ya trae las 11 tiendas
cursor = conexion.cursor()

# Pregunta 1: ¿cuáles venden más de medio millón?
cursor.execute("SELECT nombre, ventas FROM tiendas WHERE ventas > ?", (500000,))
print(cursor.fetchall())

# Pregunta 2: el top 3, de mayor a menor
cursor.execute("SELECT nombre, ventas FROM tiendas ORDER BY ventas DESC LIMIT 3")
for nombre, ventas in cursor.fetchall():
    print(f"{nombre}: {ventas} pesos")

conexion.close()
