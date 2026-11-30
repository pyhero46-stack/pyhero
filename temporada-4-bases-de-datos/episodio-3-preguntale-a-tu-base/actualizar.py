import sqlite3

conexion = sqlite3.connect("tiendas.db")
cursor = conexion.cursor()

# Cancún vendió más: le cambias las ventas (solo a Cancún, gracias al WHERE)
cursor.execute("UPDATE tiendas SET ventas = ? WHERE nombre = ?", (450000, "Cancún"))
conexion.commit()
print("Tiendas actualizadas:", cursor.rowcount)

conexion.close()
