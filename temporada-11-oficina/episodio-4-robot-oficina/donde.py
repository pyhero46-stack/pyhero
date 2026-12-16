# ¿Desde dónde me arrancaron? Corre este script a mano... y desde otra carpeta
from pathlib import Path

print("Carpeta de trabajo:", Path.cwd())             # desde donde te arrancaron (cambia)
print("Carpeta del script:", Path(__file__).parent)  # donde vive el .py (no cambia)
print("¿Veo los reportes?", Path("reportes_tiendas").exists())
