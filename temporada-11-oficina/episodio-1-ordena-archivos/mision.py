# Misión resuelta: ordenar una carpeta de Descargas por tipo de archivo
import shutil
from pathlib import Path

SIMULACRO = True  # cuando el simulacro se vea bien, cámbialo a False

carpeta = Path("descargas_prueba")
tipos = {
    ".jpg": "imagenes", ".png": "imagenes",
    ".pdf": "documentos", ".docx": "documentos", ".txt": "documentos",
    ".xlsx": "excel", ".csv": "excel",
}

for archivo in list(carpeta.iterdir()):
    if archivo.is_dir():
        continue
    tipo = tipos.get(archivo.suffix.lower(), "otros")
    destino = carpeta / tipo / archivo.name
    if SIMULACRO:
        print(f"[simulacro] {archivo.name:22} -> {tipo}/")
        continue
    if destino.exists():
        print(f"¡Ojo! {tipo}/{archivo.name} ya existe: no lo toco")
        continue
    destino.parent.mkdir(exist_ok=True)
    shutil.move(archivo, destino)
    print(f"{archivo.name:22} -> {tipo}/")
