# Temporada 13 · Episodio 1: abre tu primera factura
import xml.etree.ElementTree as ET

arbol = ET.parse("factura.xml")  # lee el XML completo
raiz = arbol.getroot()           # la etiqueta de afuera: el Comprobante
print(raiz.tag)

print("Fecha:", raiz.get("Fecha"))
print("Subtotal:", raiz.get("SubTotal"))
print("Total:", raiz.get("Total"))
