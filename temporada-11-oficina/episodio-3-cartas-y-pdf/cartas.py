# Una carta de Word por tienda, con la plantilla y SIN perder el formato
from pathlib import Path
import pandas as pd
from docx import Document

resumen = pd.read_excel("reporte/consolidado.xlsx", sheet_name="Resumen")
salida = Path("cartas")
salida.mkdir(exist_ok=True)

for i, fila in resumen.iterrows():
    lugar = i + 1
    datos = {
        "{{tienda}}": fila["Tienda"],
        "{{ventas}}": f"${fila['Ventas']:,}",
        "{{lugar}}": str(lugar),
    }
    carta = Document("plantilla.docx")
    for parrafo in carta.paragraphs:
        for pedazo in parrafo.runs:
            for clave, valor in datos.items():
                pedazo.text = pedazo.text.replace(clave, valor)
    nombre = f"carta_{lugar:02d}_{fila['Tienda'].split()[-1]}.docx"
    carta.save(salida / nombre)
    print(nombre)

print(len(resumen), "cartas listas")
