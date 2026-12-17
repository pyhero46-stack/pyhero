# Temporada 13 · Episodio 3: ¿cuánto IVA pagaste?
import xml.etree.ElementTree as ET
from pathlib import Path

import pandas as pd

ns = {"cfdi": "http://www.sat.gob.mx/cfd/4", "tfd": "http://www.sat.gob.mx/TimbreFiscalDigital"}
renglones = []
for archivo in Path("facturas").glob("*.xml"):
    raiz = ET.parse(archivo).getroot()
    impuestos = raiz.find("cfdi:Impuestos", ns)  # el resumen de impuestos de toda la factura
    renglones.append({"Fecha": raiz.get("Fecha")[:10],
                      "Proveedor": raiz.find("cfdi:Emisor", ns).get("Nombre"),
                      "Subtotal": float(raiz.get("SubTotal")),
                      "IVA": float(impuestos.get("TotalImpuestosTrasladados")),
                      "Total": float(raiz.get("Total")),
                      "UUID": raiz.find("cfdi:Complemento/tfd:TimbreFiscalDigital", ns).get("UUID")})
tabla = pd.DataFrame(renglones).drop_duplicates("UUID")

print(f"Subtotal: ${tabla['Subtotal'].sum():>11,.2f}")
print(f"IVA:      ${tabla['IVA'].sum():>11,.2f}")
print(f"Total:    ${tabla['Total'].sum():>11,.2f}")
print(tabla.groupby("Proveedor")["IVA"].sum().sort_values(ascending=False).round(2).to_string())
