# Misión resuelta: además del resumen, una hoja por ciudad
from pathlib import Path
import pandas as pd

entrada = Path("ordenados")
salida = Path("reporte")
salida.mkdir(exist_ok=True)

tablas = [pd.read_excel(archivo) for archivo in entrada.glob("*.xlsx")]
todo = pd.concat(tablas)

resumen = todo.groupby("Tienda")[["Ventas", "Clientes"]].sum()
resumen = resumen.sort_values("Ventas", ascending=False)

with pd.ExcelWriter(salida / "por_ciudad.xlsx") as excel:
    resumen.to_excel(excel, sheet_name="Resumen")
    for ciudad, tabla in todo.groupby("Ciudad"):
        tabla.to_excel(excel, sheet_name=ciudad, index=False)
        print(f"Hoja {ciudad}: {len(tabla)} renglones, ${tabla['Ventas'].sum():,}")
