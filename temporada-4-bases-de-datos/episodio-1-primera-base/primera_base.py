import sqlite3

conexion = sqlite3.connect("tiendas.db")
cursor = conexion.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS tiendas (
        id INTEGER PRIMARY KEY,
        nombre TEXT,
        ciudad TEXT,
        ventas INTEGER
    )
""")

cursor.execute("INSERT INTO tiendas (nombre, ciudad, ventas) VALUES ('Centro', 'CDMX', 820000)")
conexion.commit()

cursor.execute("SELECT * FROM tiendas")
print(cursor.fetchall())

conexion.close()
