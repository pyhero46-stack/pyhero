import sqlite3

conexion = sqlite3.connect("tiendas.db")
cursor = conexion.cursor()

nombre = "D'Leon"
ciudad = "Saltillo"
ventas = 210000

# MAL: con f-string, la comilla de D'Leon rompe el SQL
# cursor.execute(f"INSERT INTO tiendas (nombre, ciudad, ventas) VALUES ('{nombre}', '{ciudad}', {ventas})")

# BIEN: con huecos (?), Python acomoda los datos por ti
cursor.execute("INSERT INTO tiendas (nombre, ciudad, ventas) VALUES (?, ?, ?)", (nombre, ciudad, ventas))
conexion.commit()
print("¡Tienda guardada!")

conexion.close()
