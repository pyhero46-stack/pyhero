import sqlite3

conexion = sqlite3.connect("mis_juegos.db")
cursor = conexion.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS videojuegos (
        id INTEGER PRIMARY KEY,
        nombre TEXT,
        consola TEXT,
        horas INTEGER
    )
""")

cursor.execute("INSERT INTO videojuegos (nombre, consola, horas) VALUES ('Aventura Pixel', 'PC', 40)")
cursor.execute("INSERT INTO videojuegos (nombre, consola, horas) VALUES ('Carreras 8-bit', 'Switch', 25)")
cursor.execute("INSERT INTO videojuegos (nombre, consola, horas) VALUES ('Dragones de Código', 'PS5', 60)")
conexion.commit()

cursor.execute("SELECT * FROM videojuegos")
print(cursor.fetchall())

conexion.close()
