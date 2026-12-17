# Temporada 13 · Episodio 3 · MISIÓN (resuelta): el resumen de cada proveedor, en pesos, en Excel
import xml.etree.ElementTree as ET
from pathlib import Path

import pandas as pd

ns = {"cfdi": "http://www.sat.gob.mx/cfd/4", "tfd": "http://www.sat.gob.mx/TimbreFiscalDigital"}
renglones = []
for archivo in Path("facturas").glob("*.xml"):
    raiz = ET.parse(archivo).getroot()
    cambio = float(raiz.get("TipoCambio", "1"))
    renglones.append({"Proveedor": raiz.find("cfdi:Emisor", ns).get("Nombre"),
                      "Subtotal": float(raiz.get("SubTotal")) * cambio,
                      "IVA": float(raiz.find("cfdi:Impuestos", ns).get("TotalImpuestosTrasladados")) * cambio,
                      "Total": float(raiz.get("Total")) * cambio,
                      "UUID": raiz.find("cfdi:Complemento/tfd:TimbreFiscalDigital", ns).get("UUID")})
tabla = pd.DataFrame(renglones).drop_duplicates("UUID")

resumen = tabla.groupby("Proveedor")[["Subtotal", "IVA", "Total"]].sum().round(2)
resumen["Facturas"] = tabla.groupby("Proveedor").size()
resumen = resumen.sort_values("Total", ascending=False)
resumen.to_excel("resumen_proveedores.xlsx")
print(resumen.to_string())
