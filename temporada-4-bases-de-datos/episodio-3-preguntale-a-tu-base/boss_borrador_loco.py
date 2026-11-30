import shutil
import sqlite3

shutil.copy("tiendas.db", "respaldo.db")  # antes de borrar: una copia, por si las moscas

conexion = sqlite3.connect("tiendas.db")
cursor = conexion.cursor()

# MAL: sin WHERE, el DELETE se lleva TODAS las tiendas
# cursor.execute("DELETE FROM tiendas")

# BIEN: con WHERE, solo la tienda que cerró
cursor.execute("DELETE FROM tiendas WHERE nombre = ?", ("D'Leon",))
conexion.commit()
print("Tiendas borradas:", cursor.rowcount)

conexion.close()
