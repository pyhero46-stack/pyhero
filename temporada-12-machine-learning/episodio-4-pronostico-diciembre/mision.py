# Temporada 12 · Episodio 4 · MISIÓN (resuelta): la opción "Pronóstico" del Centro de Mando
# Primero corre pronostico.py: crea modelo_ventas.joblib
import joblib
import pandas as pd

bosque = joblib.load("modelo_ventas.joblib")  # el modelo ya entrenado: ¡no hay que entrenar otra vez!
columnas = bosque.feature_names_in_

print("=== CENTRO DE MANDO PYHERO · PRONÓSTICO ===")
tienda = "Tienda PyHero " + input("Tienda (Centro, Polanco, Mérida…): ")
fecha = pd.Timestamp(input("Fecha (AAAA-MM-DD): "))
promo = input("¿Hay promoción? (s/n): ") == "s"

if "Tienda_" + tienda not in columnas:
    print("No conozco esa tienda")
else:
    dia = pd.DataFrame({"Tienda": [tienda], "FinDeSemana": [int(fecha.dayofweek >= 5)], "Promo": [int(promo)]})
    X = pd.get_dummies(dia, columns=["Tienda"]).reindex(columns=columnas, fill_value=False)
    print(f"Pronóstico para {tienda} el {fecha:%d/%m/%Y}: ${bosque.predict(X)[0]:,.0f}")
