# Temporada 13 · Episodio 4: tu reporte de gastos del año
import xml.etree.ElementTree as ET
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ns = {"cfdi": "http://www.sat.gob.mx/cfd/4", "tfd": "http://www.sat.gob.mx/TimbreFiscalDigital"}
renglones, rotos = [], []
for archivo in sorted(Path("facturas").glob("*.xml")):
    try:
        raiz = ET.parse(archivo).getroot()
    except ET.ParseError as error:  # un XML que no se puede leer
        rotos.append(archivo.name)
        print("No pude leer", archivo.name, "-", error)
        continue
    cambio = float(raiz.get("TipoCambio", "1"))
    renglones.append({"Fecha": raiz.get("Fecha")[:10],
                      "Proveedor": raiz.find("cfdi:Emisor", ns).get("Nombre"),
                      "Subtotal": float(raiz.get("SubTotal")) * cambio,
                      "IVA": float(raiz.find("cfdi:Impuestos", ns).get("TotalImpuestosTrasladados")) * cambio,
                      "Total": float(raiz.get("Total")) * cambio,
                      "UUID": raiz.find("cfdi:Complemento/tfd:TimbreFiscalDigital", ns).get("UUID")})

tabla = pd.DataFrame(renglones).drop_duplicates("UUID").sort_values("Fecha")
tabla["Mes"] = pd.to_datetime(tabla["Fecha"]).dt.month
por_mes = tabla.groupby("Mes")[["Subtotal", "IVA", "Total"]].sum().round(2)
por_proveedor = tabla.groupby("Proveedor")[["Subtotal", "IVA", "Total"]].sum().round(2)

with pd.ExcelWriter("reporte_2026.xlsx") as excel:  # un Excel con tres hojas
    tabla.to_excel(excel, sheet_name="Facturas", index=False)
    por_mes.to_excel(excel, sheet_name="Por mes")
    por_proveedor.sort_values("Total", ascending=False).to_excel(excel, sheet_name="Por proveedor")

por_mes["Total"].plot(kind="bar", color="#e5c07b", title="Gastos de 2026 por mes")
plt.tight_layout()
plt.savefig("gastos_2026.png")

print(len(tabla), "facturas leídas,", len(rotos), "para revisar")
print(f"Gastos del año: ${tabla['Total'].sum():,.2f}  (IVA: ${tabla['IVA'].sum():,.2f})")
print("Reporte guardado en reporte_2026.xlsx")
