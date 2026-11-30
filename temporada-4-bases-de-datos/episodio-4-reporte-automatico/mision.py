import sqlite3
import pandas as pd

df = pd.read_excel("sucursales.xlsx")
conexion = sqlite3.connect("pyhero.db")
df.to_sql("sucursales", conexion, if_exists="replace", index=False)

# Misión: el reporte también trae los clientes de cada ciudad
consulta = """
    SELECT ciudad, SUM(ventas) AS total, SUM(clientes) AS clientes
    FROM sucursales
    GROUP BY ciudad
    ORDER BY total DESC
"""
reporte = pd.read_sql(consulta, conexion)
conexion.close()

reporte.to_excel("reporte_clientes.xlsx", index=False)
print(reporte)
