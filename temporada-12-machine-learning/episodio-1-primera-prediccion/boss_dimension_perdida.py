# Temporada 12 · Episodio 1 · BOSS: la Dimensión Perdida
# Este código TRUENA a propósito. ¿Ves la diferencia con prediccion.py?
import pandas as pd
from sklearn.linear_model import LinearRegression

datos = pd.read_excel("ventas_2026.xlsx")
centro = datos[datos["Tienda"] == "Tienda PyHero Centro"]

X = centro["Clientes"]    # un solo corchete: ¿es una tabla?
y = centro["Ventas"]

modelo = LinearRegression()
modelo.fit(X, y)
print(f"Cada cliente deja ${modelo.coef_[0]:,.0f}")
