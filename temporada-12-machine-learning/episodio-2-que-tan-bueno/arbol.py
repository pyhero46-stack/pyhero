# Temporada 12 · Episodio 2: un árbol de preguntas
import pandas as pd
from sklearn.tree import DecisionTreeRegressor, export_text

datos = pd.read_excel("ventas_2026.xlsx")
centro = datos[datos["Tienda"] == "Tienda PyHero Centro"]
X = centro[["Clientes", "FinDeSemana", "Promo"]]
y = centro["Ventas"]

arbol = DecisionTreeRegressor(max_depth=2, random_state=0)  # solo 2 niveles de preguntas
arbol.fit(X, y)
print(export_text(arbol, feature_names=list(X.columns)))
