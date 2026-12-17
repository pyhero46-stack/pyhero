# Temporada 12 · Episodio 1 · MISIÓN (resuelta): predecir con dos columnas
import pandas as pd
from sklearn.linear_model import LinearRegression

datos = pd.read_excel("ventas_2026.xlsx")
centro = datos[datos["Tienda"] == "Tienda PyHero Centro"]

X = centro[["Clientes", "Promo"]]  # dos columnas: los clientes y si hubo promoción (1) o no (0)
y = centro["Ventas"]

modelo = LinearRegression()
modelo.fit(X, y)
for columna, cuanto in zip(X.columns, modelo.coef_):
    print(f"{columna:8} {cuanto:+,.0f}")

dias = pd.DataFrame({"Clientes": [60, 60], "Promo": [0, 1]})
for promo, venta in zip(dias["Promo"], modelo.predict(dias)):
    print(f"60 clientes, {'con' if promo else 'sin'} promoción: ${venta:,.0f}")
