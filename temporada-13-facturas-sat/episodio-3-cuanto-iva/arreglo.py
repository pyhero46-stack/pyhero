# Temporada 13 · Episodio 3: el arreglo del Boss (todo en pesos con el TipoCambio)
import xml.etree.ElementTree as ET
from pathlib import Path

import pandas as pd

ns = {"cfdi": "http://www.sat.gob.mx/cfd/4", "tfd": "http://www.sat.gob.mx/TimbreFiscalDigital"}
renglones = []
for archivo in Path("facturas").glob("*.xml"):
    raiz = ET.parse(archivo).getroot()
    cambio = float(raiz.get("TipoCambio", "1"))  # en pesos no viene: vale 1
    impuestos = raiz.find("cfdi:Impuestos", ns)
    renglones.append({"Fecha": raiz.get("Fecha")[:10],
                      "Proveedor": raiz.find("cfdi:Emisor", ns).get("Nombre"),
                      "Subtotal": float(raiz.get("SubTotal")) * cambio,
                      "IVA": float(impuestos.get("TotalImpuestosTrasladados")) * cambio,
                      "Total": float(raiz.get("Total")) * cambio,
                      "UUID": raiz.find("cfdi:Complemento/tfd:TimbreFiscalDigital", ns).get("UUID")})
tabla = pd.DataFrame(renglones).drop_duplicates("UUID")

print(f"Subtotal: ${tabla['Subtotal'].sum():>11,.2f}")
print(f"IVA:      ${tabla['IVA'].sum():>11,.2f}")
print(f"Total:    ${tabla['Total'].sum():>11,.2f}")
servidores = tabla[tabla["Proveedor"] == "SERVIDORES NUBE MX"]
print(f"Los servidores, en pesos: ${servidores['Total'].sum():,.2f} en {len(servidores)} facturas")
