# Temporada 12 · Episodio 3 · MISIÓN (resuelta): la probabilidad de récord de cada tipo de día
import pandas as pd
from sklearn.linear_model import LogisticRegression

datos = pd.read_excel("ventas_2026.xlsx")
tope = datos.groupby("Tienda")["Ventas"].transform("quantile", 0.95)
datos["Record"] = (datos["Ventas"] >= tope).astype(int)

X = datos[["FinDeSemana", "Promo"]]
y = datos["Record"]
modelo = LogisticRegression()
modelo.fit(X, y)

dias = pd.DataFrame({"FinDeSemana": [0, 0, 1, 1], "Promo": [0, 1, 0, 1]})
nombres = ["entre semana, sin promo", "entre semana, con promo", "fin de semana, sin promo",
           "fin de semana, con promo"]
for nombre, p in zip(nombres, modelo.predict_proba(dias)[:, 1]):
    print(f"{nombre:25} {p:5.0%}")
