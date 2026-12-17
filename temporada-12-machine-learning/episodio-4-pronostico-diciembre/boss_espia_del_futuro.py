# Temporada 12 · Episodio 4 · BOSS FINAL: el Espía del Futuro
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

datos = pd.read_excel("ventas_2026.xlsx")
X = pd.get_dummies(datos[["Tienda", "FinDeSemana", "Promo", "Clientes"]], columns=["Tienda"])  # ¡y los clientes!
y = datos["Ventas"]
X_aprende, X_examen, y_aprende, y_examen = train_test_split(X, y, test_size=0.25, random_state=0)

espia = RandomForestRegressor(random_state=0)
espia.fit(X_aprende, y_aprende)
print(f"Calificación en el examen: {espia.score(X_examen, y_examen):.2f}")

# Ahora sí: el primer sábado de diciembre, con promoción, en las 10 tiendas
sabado = pd.DataFrame({"Tienda": datos["Tienda"].unique(), "FinDeSemana": 1, "Promo": 1})
print(espia.predict(pd.get_dummies(sabado, columns=["Tienda"])))
