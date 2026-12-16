# Ordena los reportes de las tiendas, sin pisar ninguno
import shutil
from pathlib import Path
import pandas as pd

entrada = Path("reportes_tiendas")
salida = Path("ordenados")
salida.mkdir(exist_ok=True)


def limpiar(texto):
    texto = texto.lower().replace(" ", "-")
    return texto.translate(str.maketrans("áéíóúñ", "aeioun"))


for archivo in entrada.glob("*.xlsx"):
    tienda = pd.read_excel(archivo)["Tienda"][0]
    nombre = tienda.replace("Tienda PyHero ", "")
    destino = salida / f"2026-11_{limpiar(nombre)}.xlsx"
    if destino.exists():
        print(f"¡Ojo! {destino.name} ya existe: no lo toco")
        continue
    shutil.move(archivo, destino)
    print(f"{archivo.name:27} -> {destino.name}")

print(len(list(salida.glob("*.xlsx"))), "archivos en", salida)
