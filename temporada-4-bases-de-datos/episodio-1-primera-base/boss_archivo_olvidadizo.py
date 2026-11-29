import sqlite3

# 1) guarda una tienda nueva
conexion = sqlite3.connect("tiendas.db")
cursor = conexion.cursor()
cursor.execute("INSERT INTO tiendas (nombre, ciudad, ventas) VALUES ('Polanco', 'CDMX', 690000)")
conexion.commit()  # sin esta línea, Polanco se pierde al cerrar
conexion.close()

# 2) vuelve a abrir la base: ¿sigue ahí?
conexion = sqlite3.connect("tiendas.db")
cursor = conexion.cursor()
cursor.execute("SELECT * FROM tiendas")
print(cursor.fetchall())
conexion.close()
