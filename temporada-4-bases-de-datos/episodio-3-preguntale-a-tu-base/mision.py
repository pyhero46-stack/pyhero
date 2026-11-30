import sqlite3

conexion = sqlite3.connect("mis_juegos.db")  # la de la misión del Episodio 2: ya trae 5 juegos
cursor = conexion.cursor()

# Le echaste más horas a tu favorito
cursor.execute("UPDATE videojuegos SET horas = ? WHERE nombre = ?", (80, "Aventura Pixel"))
conexion.commit()

# Tu top 3: los juegos con más horas
cursor.execute("SELECT nombre, horas FROM videojuegos ORDER BY horas DESC LIMIT 3")
for nombre, horas in cursor.fetchall():
    print(f"{nombre}: {horas} horas")

conexion.close()
