# Temporada 12 · Episodio 3: ¿cuáles fueron días récord?
import pandas as pd

datos = pd.read_excel("ventas_2026.xlsx")
tope = datos.groupby("Tienda")["Ventas"].transform("quantile", 0.95)  # el 5% más alto de CADA tienda
datos["Record"] = (datos["Ventas"] >= tope).astype(int)  # 1 = día récord, 0 = día normal

print(datos["Record"].sum(), "días récord de", len(datos))
print(datos.groupby(["FinDeSemana", "Promo"])["Record"].mean().round(2))
