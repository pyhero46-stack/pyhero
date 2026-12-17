# Temporada 12 · Episodio 1: cada día de Centro, un puntito
import matplotlib.pyplot as plt
import pandas as pd

datos = pd.read_excel("ventas_2026.xlsx")
centro = datos[datos["Tienda"] == "Tienda PyHero Centro"]
print(len(centro), "días de la Tienda PyHero Centro")
print(centro[["Fecha", "Dia", "Clientes", "Ventas"]].head())

plt.scatter(centro["Clientes"], centro["Ventas"], alpha=0.5)
plt.title("Tienda PyHero Centro, enero a noviembre de 2026")
plt.xlabel("Clientes del día")
plt.ylabel("Ventas del día ($)")
plt.savefig("puntos.png")
plt.show()
