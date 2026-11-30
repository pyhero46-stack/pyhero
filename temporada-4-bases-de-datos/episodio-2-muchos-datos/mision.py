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

juegos = [
    ("Aventura Pixel", "PC", 40),
    ("Carreras 8-bit", "Switch", 25),
    ("Dragones de Código", "PS5", 60),
    ("Granja Retro", "PC", 120),
    ("Fútbol Arcade", "Xbox", 35),
]
cursor.executemany("INSERT INTO videojuegos (nombre, consola, horas) VALUES (?, ?, ?)", juegos)
conexion.commit()

cursor.execute("SELECT * FROM videojuegos")
for fila in cursor.fetchall():
    print(f"{fila[1]} ({fila[2]}): {fila[3]} horas")

conexion.close()
