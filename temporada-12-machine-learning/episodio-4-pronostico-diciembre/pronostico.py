# Temporada 12 · Episodio 4: el pronóstico de diciembre
import joblib
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.ensemble import RandomForestRegressor

datos = pd.read_excel("ventas_2026.xlsx")
X = pd.get_dummies(datos[["Tienda", "FinDeSemana", "Promo"]], columns=["Tienda"])
y = datos["Ventas"]
bosque = RandomForestRegressor(random_state=0)
bosque.fit(X, y)  # ya lo calificamos: ahora aprende con TODOS los días

# Los 31 días de diciembre en las 10 tiendas (con promoción todos los sábados)
dias = pd.DataFrame({"Fecha": pd.date_range("2026-12-01", "2026-12-31")})
dias["FinDeSemana"] = (dias["Fecha"].dt.dayofweek >= 5).astype(int)
dias["Promo"] = (dias["Fecha"].dt.dayofweek == 5).astype(int)
diciembre = dias.merge(pd.DataFrame({"Tienda": datos["Tienda"].unique()}), how="cross")
print(len(diciembre), "días por predecir")

X_dic = pd.get_dummies(diciembre[["Tienda", "FinDeSemana", "Promo"]], columns=["Tienda"])
diciembre["Pronostico"] = bosque.predict(X_dic)
por_tienda = diciembre.groupby("Tienda")["Pronostico"].sum().sort_values()
por_tienda.index = por_tienda.index.str.replace("Tienda PyHero ", "")
for tienda, venta in por_tienda.items():
    print(f"{tienda:12} ${venta:>12,.0f}")
print(f"{'TOTAL':12} ${por_tienda.sum():>12,.0f}")

por_tienda.plot(kind="barh", color="#c792ea", title="Pronóstico de diciembre")
plt.tight_layout()
plt.savefig("pronostico_diciembre.png")
joblib.dump(bosque, "modelo_ventas.joblib")  # guarda el modelo ya entrenado
print("Modelo guardado en modelo_ventas.joblib")
