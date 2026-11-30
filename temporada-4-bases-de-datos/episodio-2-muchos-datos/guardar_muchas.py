import sqlite3

conexion = sqlite3.connect("tiendas.db")  # la del Episodio 1: ya trae Centro y Polanco
cursor = conexion.cursor()

nuevas = [
    ("Guadalajara", "Guadalajara", 540000),
    ("Monterrey", "Monterrey", 610000),
    ("Puebla", "Puebla", 310000),
    ("Querétaro", "Querétaro", 280000),
    ("Mérida", "Mérida", 190000),
    ("Tijuana", "Tijuana", 230000),
    ("León", "León", 150000),
    ("Cancún", "Cancún", 370000),
]
cursor.executemany("INSERT INTO tiendas (nombre, ciudad, ventas) VALUES (?, ?, ?)", nuevas)
conexion.commit()
print(cursor.rowcount, "tiendas nuevas")

conexion.close()
