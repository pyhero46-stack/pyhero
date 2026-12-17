# Temporada 12 · Episodio 2: el arreglo del Boss (un árbol con límite… y la recta)
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor

datos = pd.read_excel("ventas_2026.xlsx")
datos["DiaDelMes"] = datos["Fecha"].dt.day
centro = datos[datos["Tienda"] == "Tienda PyHero Centro"]
X = centro[["Clientes", "FinDeSemana", "Promo", "DiaDelMes"]]
y = centro["Ventas"]
X_aprende, X_examen, y_aprende, y_examen = train_test_split(X, y, test_size=0.25, random_state=0)

modelos = {
    "árbol sin límite": DecisionTreeRegressor(random_state=0),
    "árbol max_depth=4": DecisionTreeRegressor(max_depth=4, random_state=0),
    "la recta": LinearRegression(),
}
print(f"{'modelo':18} {'aprende':>8} {'examen':>8}")
for nombre, modelo in modelos.items():
    modelo.fit(X_aprende, y_aprende)
    print(f"{nombre:18} {modelo.score(X_aprende, y_aprende):8.2f} {modelo.score(X_examen, y_examen):8.2f}")
