# Temporada 12 · Episodio 2 · BOSS: el Modelo Tramposo
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor

datos = pd.read_excel("ventas_2026.xlsx")
datos["DiaDelMes"] = datos["Fecha"].dt.day  # una columna más: el día del mes (1 a 31)
centro = datos[datos["Tienda"] == "Tienda PyHero Centro"]
X = centro[["Clientes", "FinDeSemana", "Promo", "DiaDelMes"]]
y = centro["Ventas"]

arbol = DecisionTreeRegressor(random_state=0)  # sin límite de preguntas
arbol.fit(X, y)
print(f"Calificación con los mismos días: {arbol.score(X, y):.2f}")

# ¿Y si le hacemos un examen de verdad?
X_aprende, X_examen, y_aprende, y_examen = train_test_split(X, y, test_size=0.25, random_state=0)
arbol = DecisionTreeRegressor(random_state=0)
arbol.fit(X_aprende, y_aprende)
print(f"Con los días que ya vio:  {arbol.score(X_aprende, y_aprende):.2f}")
print(f"Con días nuevos (examen): {arbol.score(X_examen, y_examen):.2f}")
