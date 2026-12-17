# Temporada 13 · Episodio 2: el arreglo del Boss (una factura por UUID)
import xml.etree.ElementTree as ET
from pathlib import Path

import pandas as pd

ns = {"cfdi": "http://www.sat.gob.mx/cfd/4", "tfd": "http://www.sat.gob.mx/TimbreFiscalDigital"}
renglones = []
for archivo in Path("facturas").glob("*.xml"):
    raiz = ET.parse(archivo).getroot()
    emisor = raiz.find("cfdi:Emisor", ns)
    timbre = raiz.find("cfdi:Complemento/tfd:TimbreFiscalDigital", ns)
    renglones.append({"Fecha": raiz.get("Fecha")[:10], "Proveedor": emisor.get("Nombre"),
                      "Total": float(raiz.get("Total")), "UUID": timbre.get("UUID"), "Archivo": archivo.name})
tabla = pd.DataFrame(renglones).sort_values("Fecha")

tabla = tabla.drop_duplicates("UUID")  # el UUID es único: si se repite, es la misma factura
tabla.to_excel("mis_facturas.xlsx", index=False)
print(len(tabla), "facturas")
print(f"Gastaste: ${tabla['Total'].sum():,.2f}")
