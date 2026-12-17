# Temporada 13 · Episodio 2 · MISIÓN (resuelta): cuánto gastaste cada mes
import matplotlib.pyplot as plt
import pandas as pd

tabla = pd.read_excel("mis_facturas.xlsx")  # el Excel que hizo arreglo.py
tabla["Mes"] = pd.to_datetime(tabla["Fecha"]).dt.month
por_mes = tabla.groupby("Mes")["Total"].sum()
print(por_mes.round(2))
print("El mes que más gastaste:", por_mes.idxmax())

por_mes.plot(kind="bar", color="#e5c07b", title="Gastos por mes")
plt.tight_layout()
plt.savefig("gastos_por_mes.png")
