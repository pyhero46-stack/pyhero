# Misión resuelta: una constancia en PDF para cada una de las 3 mejores tiendas, con su lugar y su medalla
from pathlib import Path
import pandas as pd
from fpdf import FPDF

resumen = pd.read_excel("reporte/consolidado.xlsx", sheet_name="Resumen")
salida = Path("constancias")
salida.mkdir(exist_ok=True)

medallas = [("oro", (212, 175, 55)), ("plata", (168, 169, 173)), ("bronce", (176, 110, 60))]

for i, fila in resumen.head(3).iterrows():
    lugar = i + 1
    medalla, color = medallas[i]

    pdf = FPDF(orientation="landscape")
    pdf.add_page()
    pdf.set_draw_color(*color)
    pdf.set_line_width(2)
    pdf.rect(10, 10, 277, 190)

    # La medalla: un círculo con el lugar adentro
    pdf.set_fill_color(*color)
    pdf.ellipse(133.5, 35, 30, 30, style="F")
    pdf.set_xy(133.5, 35)
    pdf.set_font("Helvetica", "B", 28)
    pdf.set_text_color(255, 255, 255)
    pdf.cell(30, 30, str(lugar), align="C")

    pdf.set_text_color(0, 0, 0)
    pdf.set_y(75)
    pdf.set_font("Helvetica", "B", 40)
    pdf.cell(0, 20, "CONSTANCIA", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 18)
    pdf.cell(0, 16, f"Medalla de {medalla} para la", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "B", 32)
    pdf.cell(0, 20, fila["Tienda"], align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 18)
    pdf.cell(0, 16, f"lugar {lugar} en ventas de noviembre: ${fila['Ventas']:,}", align="C")

    nombre = salida / f"constancia_{lugar}_{fila['Tienda'].split()[-1]}.pdf"
    pdf.output(nombre)
    print(nombre, "lista")
