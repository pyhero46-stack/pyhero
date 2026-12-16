# Junta los 10 Excel de las tiendas en uno solo, con un resumen
from pathlib import Path
import pandas as pd

entrada = Path("ordenados")
salida = Path("reporte")
salida.mkdir(exist_ok=True)

tablas = []
for archivo in entrada.glob("*.xlsx"):
    tabla = pd.read_excel(archivo)
    tablas.append(tabla)
    print(f"{archivo.name:26} {len(tabla)} renglones")

todo = pd.concat(tablas)
print(len(todo), "renglones en total")

resumen = todo.groupby("Tienda")[["Ventas", "Clientes"]].sum()
resumen = resumen.sort_values("Ventas", ascending=False)
print(resumen)
print(f"Total: ${resumen['Ventas'].sum():,}")

with pd.ExcelWriter(salida / "consolidado.xlsx", engine="openpyxl") as excel:
    resumen.to_excel(excel, sheet_name="Resumen")
    todo.to_excel(excel, sheet_name="Todos los días", index=False)
    hoja = excel.sheets["Resumen"]
    hoja.column_dimensions["A"].width = 28
    hoja.column_dimensions["B"].width = 14
    for celda in hoja["B"][1:]:
        celda.number_format = "$#,##0"
