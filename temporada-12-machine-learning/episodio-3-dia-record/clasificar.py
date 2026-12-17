# Temporada 12 · Episodio 3: ¿será día récord? Clasificar (sí o no)
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

datos = pd.read_excel("ventas_2026.xlsx")
tope = datos.groupby("Tienda")["Ventas"].transform("quantile", 0.95)
datos["Record"] = (datos["Ventas"] >= tope).astype(int)

X = datos[["FinDeSemana", "Promo"]]
y = datos["Record"]
X_aprende, X_examen, y_aprende, y_examen = train_test_split(
    X, y, test_size=0.25, random_state=0, stratify=y)  # stratify: récords en la misma proporción

modelo = LogisticRegression()
modelo.fit(X_aprende, y_aprende)
print(f"Aciertos en el examen: {modelo.score(X_examen, y_examen):.0%}")

sabado = pd.DataFrame({"FinDeSemana": [1], "Promo": [1]})
print("¿Un sábado con promoción será récord?", modelo.predict(sabado)[0])
print(f"Probabilidad: {modelo.predict_proba(sabado)[0][1]:.0%}")
