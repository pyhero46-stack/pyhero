import sqlite3
import pandas as pd

conexion = sqlite3.connect("pyhero.db")

consulta = """
    SELECT ciudad, SUM(ventas) AS total
    FROM sucursales
    GROUP BY ciudad
    ORDER BY total DESC
"""
df = pd.read_sql(consulta, conexion)
print(df)

conexion.close()
