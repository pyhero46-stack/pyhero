# Temporada 12 · Episodio 1: tu primera predicción con machine learning
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.linear_model import LinearRegression

datos = pd.read_excel("ventas_2026.xlsx")
centro = datos[datos["Tienda"] == "Tienda PyHero Centro"]

X = centro[["Clientes"]]  # lo que ya sabes: una TABLA
y = centro["Ventas"]      # lo que quieres predecir

modelo = LinearRegression()
modelo.fit(X, y)          # aprende de los 334 días
print(f"Cada cliente deja ${modelo.coef_[0]:,.0f}")

nuevos = pd.DataFrame({"Clientes": [30, 45, 60]})
ventas = modelo.predict(nuevos)  # predice días que no han pasado
for clientes, venta in zip(nuevos["Clientes"], ventas):
    print(f"Con {clientes} clientes vas a vender ${venta:,.0f}")

plt.scatter(X["Clientes"], y, alpha=0.5)
plt.plot(X["Clientes"], modelo.predict(X), color="red")
plt.title("La recta que aprendió el modelo")
plt.xlabel("Clientes del día")
plt.ylabel("Ventas del día ($)")
plt.savefig("recta.png")
plt.show()
