# Temporada 13 · Episodio 1 · MISIÓN (resuelta): qué compraste en la factura
import xml.etree.ElementTree as ET

ns = {"cfdi": "http://www.sat.gob.mx/cfd/4"}
raiz = ET.parse("factura.xml").getroot()

for concepto in raiz.findall("cfdi:Conceptos/cfdi:Concepto", ns):
    cantidad = concepto.get("Cantidad")
    descripcion = concepto.get("Descripcion")
    importe = float(concepto.get("Importe"))
    print(f"{cantidad} x {descripcion:28} ${importe:>8,.2f}")

iva = float(raiz.find("cfdi:Impuestos", ns).get("TotalImpuestosTrasladados"))
print(f"{'IVA':32} ${iva:>8,.2f}")
print(f"{'TOTAL':32} ${float(raiz.get('Total')):>8,.2f}")
