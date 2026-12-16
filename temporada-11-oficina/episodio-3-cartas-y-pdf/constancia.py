# Una constancia en PDF para la tienda que quedó en primer lugar
from pathlib import Path
import pandas as pd
from fpdf import FPDF

resumen = pd.read_excel("reporte/consolidado.xlsx", sheet_name="Resumen")
primera = resumen.iloc[0]
salida = Path("constancias")
salida.mkdir(exist_ok=True)

pdf = FPDF(orientation="landscape")
pdf.add_page()
pdf.set_draw_color(46, 125, 50)
pdf.set_line_width(2)
pdf.rect(10, 10, 277, 190)

pdf.set_y(60)
pdf.set_font("Helvetica", "B", 40)
pdf.cell(0, 20, "CONSTANCIA", align="C", new_x="LMARGIN", new_y="NEXT")
pdf.set_font("Helvetica", "", 18)
pdf.cell(0, 20, "Las Tiendas PyHero reconocen a la", align="C", new_x="LMARGIN", new_y="NEXT")
pdf.set_font("Helvetica", "B", 32)
pdf.set_text_color(46, 125, 50)
pdf.cell(0, 20, primera["Tienda"], align="C", new_x="LMARGIN", new_y="NEXT")
pdf.set_text_color(0, 0, 0)
pdf.set_font("Helvetica", "", 18)
pdf.cell(0, 20, f"por el primer lugar en ventas de noviembre: ${primera['Ventas']:,}", align="C")

nombre = salida / f"constancia_{primera['Tienda'].split()[-1]}.pdf"
pdf.output(nombre)
print(nombre, "lista")
