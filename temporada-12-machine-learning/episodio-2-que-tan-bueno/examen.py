# Temporada 12 · Episodio 2: el examen de tu modelo
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

datos = pd.read_excel("ventas_2026.xlsx")
centro = datos[datos["Tienda"] == "Tienda PyHero Centro"]
X = centro[["Clientes", "FinDeSemana", "Promo"]]
y = centro["Ventas"]

# 75% de los días para aprender y 25% para el examen: días que el modelo NUNCA ve
X_aprende, X_examen, y_aprende, y_examen = train_test_split(X, y, test_size=0.25, random_state=0)
print(len(X_aprende), "días para aprender y", len(X_examen), "para el examen")

modelo = LinearRegression()
modelo.fit(X_aprende, y_aprende)

print(f"Calificación en el examen: {modelo.score(X_examen, y_examen):.2f}")
error = mean_absolute_error(y_examen, modelo.predict(X_examen))
print(f"Se equivoca por ${error:,.0f} en promedio")
