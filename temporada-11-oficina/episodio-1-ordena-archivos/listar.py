from pathlib import Path

carpeta = Path("reportes_tiendas")

for archivo in carpeta.glob("*.xlsx"):
    print(f"{archivo.stem:26} {archivo.suffix}")

print(len(list(carpeta.glob("*.xlsx"))), "archivos")
