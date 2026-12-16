# El simulacro: dice qué haría, pero no mueve nada
from pathlib import Path
import pandas as pd

entrada = Path("reportes_tiendas")
salida = Path("ordenados")


def limpiar(texto):
    texto = texto.lower().replace(" ", "-")
    return texto.translate(str.maketrans("áéíóúñ", "aeioun"))


for archivo in entrada.glob("*.xlsx"):
    ciudad = pd.read_excel(archivo)["Ciudad"][0]
    destino = salida / f"2026-11_{limpiar(ciudad)}.xlsx"
    print(f"{archivo.name:27} -> {destino.name}")
