# Boss: el Archivo Devorador
# Lo mismo que el simulacro, pero ahora mueve de verdad.
# Centro y Polanco son de la misma ciudad: los dos se llaman igual
# y shutil.move pisa el primero SIN AVISAR.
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
    ciudad = pd.read_excel(archivo)["Ciudad"][0]
    destino = salida / f"2026-11_{limpiar(ciudad)}.xlsx"
    shutil.move(archivo, destino)
    print(f"{archivo.name:27} -> {destino.name}")

print(len(list(salida.glob("*.xlsx"))), "archivos en", salida)
