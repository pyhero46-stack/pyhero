# Temporada 12 · Episodio 4: las 10 tiendas a la vez (la recta contra el bosque)
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

datos = pd.read_excel("ventas_2026.xlsx")
X = pd.get_dummies(datos[["Tienda", "FinDeSemana", "Promo"]], columns=["Tienda"])  # una columna por tienda
y = datos["Ventas"]
print(len(X.columns), "columnas:", X.columns[2], "…")

X_aprende, X_examen, y_aprende, y_examen = train_test_split(X, y, test_size=0.25, random_state=0)
for nombre, modelo in [("la recta", LinearRegression()), ("el bosque", RandomForestRegressor(random_state=0))]:
    modelo.fit(X_aprende, y_aprende)
    print(f"{nombre:10} calificación en el examen: {modelo.score(X_examen, y_examen):.2f}")
