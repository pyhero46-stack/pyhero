# Temporada 13 · Episodio 2 · BOSS: la Factura Gemela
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

print(len(tabla), "facturas, pero", tabla["UUID"].nunique(), "folios fiscales distintos")
gemelas = tabla[tabla["UUID"].duplicated(keep=False)]  # las que repiten UUID
print(gemelas[["Archivo", "Proveedor", "Total"]].to_string(index=False))
