import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# 1. Del Excel a la base
df = pd.read_excel("sucursales.xlsx")
conexion = sqlite3.connect("pyhero.db")
df.to_sql("sucursales", conexion, if_exists="replace", index=False)

# 2. La pregunta: ventas por ciudad
consulta = """
    SELECT ciudad, SUM(ventas) AS total
    FROM sucursales
    GROUP BY ciudad
    ORDER BY total DESC
"""
reporte = pd.read_sql(consulta, conexion)
conexion.close()

# 3. De vuelta a Excel, con su gráfica
reporte.to_excel("reporte.xlsx", index=False)
plt.bar(reporte["ciudad"], reporte["total"], color="royalblue")
plt.title("Ventas por ciudad")
plt.ticklabel_format(axis="y", style="plain")  # números completos, sin el "1e6"
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("reporte.png")
print("¡Reporte listo! reporte.xlsx y reporte.png")
plt.show()
