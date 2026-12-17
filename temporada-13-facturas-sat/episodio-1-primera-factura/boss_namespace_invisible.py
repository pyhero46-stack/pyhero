# Temporada 13 · Episodio 1 · BOSS: el Namespace Invisible
import xml.etree.ElementTree as ET

raiz = ET.parse("factura.xml").getroot()
emisor = raiz.find("Emisor")  # busca la etiqueta <cfdi:Emisor>… ¿o no?
print("Quién te facturó:", emisor.get("Nombre"))
