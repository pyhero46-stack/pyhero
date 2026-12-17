# Temporada 12 · Episodio 2 · MISIÓN (resuelta): ¿cuántas preguntas le dejo hacer al árbol?
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor

datos = pd.read_excel("ventas_2026.xlsx")
datos["DiaDelMes"] = datos["Fecha"].dt.day
centro = datos[datos["Tienda"] == "Tienda PyHero Centro"]
X = centro[["Clientes", "FinDeSemana", "Promo", "DiaDelMes"]]
y = centro["Ventas"]
X_aprende, X_examen, y_aprende, y_examen = train_test_split(X, y, test_size=0.25, random_state=0)

profundidades = range(1, 11)
aprende, examen = [], []
for p in profundidades:
    arbol = DecisionTreeRegressor(max_depth=p, random_state=0)
    arbol.fit(X_aprende, y_aprende)
    aprende.append(arbol.score(X_aprende, y_aprende))
    examen.append(arbol.score(X_examen, y_examen))
    print(f"max_depth={p:2}  aprende {aprende[-1]:.2f}  examen {examen[-1]:.2f}")

mejor = profundidades[examen.index(max(examen))]
print("La mejor calificación en el examen: max_depth =", mejor)

plt.plot(profundidades, aprende, marker="o", label="aprende (días que ya vio)")
plt.plot(profundidades, examen, marker="o", label="examen (días nuevos)")
plt.title("¿Cuántas preguntas le dejo hacer al árbol?")
plt.xlabel("max_depth")
plt.ylabel("calificación (score)")
plt.legend()
plt.savefig("profundidades.png")
plt.show()
