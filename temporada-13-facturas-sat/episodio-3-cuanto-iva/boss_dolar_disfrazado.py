# Temporada 13 · Episodio 3 · BOSS: el Dólar Disfrazado
import xml.etree.ElementTree as ET
from pathlib import Path

import pandas as pd

ns = {"cfdi": "http://www.sat.gob.mx/cfd/4", "tfd": "http://www.sat.gob.mx/TimbreFiscalDigital"}
renglones = []
for archivo in Path("facturas").glob("*.xml"):
    raiz = ET.parse(archivo).getroot()
    renglones.append({"Fecha": raiz.get("Fecha")[:10],
                      "Proveedor": raiz.find("cfdi:Emisor", ns).get("Nombre"),
                      "Total": float(raiz.get("Total")),
                      "Moneda": raiz.get("Moneda"),
                      "UUID": raiz.find("cfdi:Complemento/tfd:TimbreFiscalDigital", ns).get("UUID")})
tabla = pd.DataFrame(renglones).drop_duplicates("UUID").sort_values("Fecha")

servidores = tabla[tabla["Proveedor"] == "SERVIDORES NUBE MX"]  # ¿un servidor tan barato?
print(servidores.head(3)[["Fecha", "Proveedor", "Total", "Moneda"]].to_string(index=False))
print(f"Un año de servidores: ${servidores['Total'].sum():,.2f}")
