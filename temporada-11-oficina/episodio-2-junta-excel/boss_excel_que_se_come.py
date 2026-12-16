# Boss: el Excel que se Come a Sí Mismo
# Igual que juntar.py, pero guarda consolidado.xlsx en la MISMA carpeta de los 10 Excel.
# La segunda vez que lo corres, el glob("*.xlsx") también lo lee… y el total crece.
from pathlib import Path
import pandas as pd

entrada = Path("ordenados")

tablas = []
for archivo in entrada.glob("*.xlsx"):
    tabla = pd.read_excel(archivo)
    tablas.append(tabla)
    print(f"{archivo.name:26} {len(tabla)} renglones")

todo = pd.concat(tablas)
print(len(todo), "renglones en total")

resumen = todo.groupby("Tienda")[["Ventas", "Clientes"]].sum()
resumen = resumen.sort_values("Ventas", ascending=False)
print(f"Total: ${resumen['Ventas'].sum():,}")

with pd.ExcelWriter(entrada / "consolidado.xlsx") as excel:
    resumen.to_excel(excel, sheet_name="Resumen")
    todo.to_excel(excel, sheet_name="Todos los días", index=False)
