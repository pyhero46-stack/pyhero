# Temporada 13 · Episodio 1: leer la factura con su namespace
import xml.etree.ElementTree as ET

ns = {"cfdi": "http://www.sat.gob.mx/cfd/4",
      "tfd": "http://www.sat.gob.mx/TimbreFiscalDigital"}  # el apellido completo de cada prefijo

raiz = ET.parse("factura.xml").getroot()
emisor = raiz.find("cfdi:Emisor", ns)
timbre = raiz.find("cfdi:Complemento/tfd:TimbreFiscalDigital", ns)

print("Quién te facturó:", emisor.get("Nombre"))
print("Su RFC:", emisor.get("Rfc"))
print("Total: $", raiz.get("Total"))
print("Folio fiscal (UUID):", timbre.get("UUID"))
