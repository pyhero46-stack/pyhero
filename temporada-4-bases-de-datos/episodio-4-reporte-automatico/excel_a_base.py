import sqlite3
import pandas as pd

df = pd.read_excel("sucursales.xlsx")  # el Excel de las sucursales (Temporada 3)
conexion = sqlite3.connect("pyhero.db")

df.to_sql("sucursales", conexion, if_exists="replace", index=False)
print(len(df), "sucursales en la base")

conexion.close()
