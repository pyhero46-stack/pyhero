import sqlite3

conexion = sqlite3.connect("tiendas.db")
cursor = conexion.cursor()

cursor.execute("SELECT * FROM tiendas")
for fila in cursor.fetchall():
    print(f"{fila[1]}: {fila[3]} pesos")

conexion.close()
