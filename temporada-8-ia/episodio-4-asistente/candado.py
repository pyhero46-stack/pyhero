# El candado 2, solito: con la base en SOLO LECTURA, ni un DELETE puede borrar nada.

import sqlite3

conexion = sqlite3.connect("file:pyhero.db?mode=ro", uri=True)
conexion.execute("DELETE FROM sucursales WHERE ventas < (SELECT AVG(ventas) FROM sucursales)")
