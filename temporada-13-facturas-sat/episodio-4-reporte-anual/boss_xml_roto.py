# Temporada 13 · Episodio 4 · BOSS FINAL: el XML Roto
import xml.etree.ElementTree as ET
from pathlib import Path

archivos = sorted(Path("facturas").glob("*.xml"))
print(len(archivos), "archivos, ya con diciembre")
leidas = 0
for archivo in archivos:
    raiz = ET.parse(archivo).getroot()
    leidas += 1
print("Leí", leidas, "facturas")
