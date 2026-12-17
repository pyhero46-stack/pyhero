# Temporada 12 · Episodio 3: el arreglo del Boss (class_weight="balanced")
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split

datos = pd.read_excel("ventas_2026.xlsx")
tope = datos.groupby("Tienda")["Ventas"].transform("quantile", 0.95)
datos["Record"] = (datos["Ventas"] >= tope).astype(int)

X = datos[["FinDeSemana", "Promo"]]
y = datos["Record"]
X_aprende, X_examen, y_aprende, y_examen = train_test_split(
    X, y, test_size=0.25, random_state=0, stratify=y)

modelo = LogisticRegression(class_weight="balanced")  # los récords son pocos: que cuenten más
modelo.fit(X_aprende, y_aprende)
print(f"Aciertos en el examen: {modelo.score(X_examen, y_examen):.0%}")

matriz = confusion_matrix(y_examen, modelo.predict(X_examen))
print(matriz)
print(f"Días récord en el examen: {matriz[1].sum()}, y el modelo atrapó: {matriz[1][1]}")
