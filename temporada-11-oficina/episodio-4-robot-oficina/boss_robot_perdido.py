# Boss final: el Robot Perdido. A mano funciona perfecto... pero el Programador de tareas lo arranca
# desde C:\Windows\System32 y ahí no hay ningún reporte
# Antes, en OTRA terminal, prende el servidor de prueba:  python -m aiosmtpd -n -l localhost:1025
import shutil
import smtplib
from datetime import date, timedelta
from email.message import EmailMessage
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
import pandas as pd
from fpdf import FPDF

matplotlib.use("Agg")  # la gráfica se dibuja sin abrir ventanas: el robot trabaja solo

MES = (date.today().replace(day=1) - timedelta(days=1)).strftime("%Y-%m")  # el mes pasado
ENTRADA = Path("reportes_tiendas")  # rutas relativas: ¿relativas a QUÉ carpeta?
ORDENADOS = Path("ordenados")
REPORTE = Path("reporte")


def limpiar(texto):
    texto = texto.lower().replace(" ", "-")
    return texto.translate(str.maketrans("áéíóúñ", "aeioun"))


def ordenar():
    archivos = list(ENTRADA.glob("*.xlsx"))
    print(f"1. Ordenar: llegaron {len(archivos)} reportes")
    for archivo in archivos:
        tienda = pd.read_excel(archivo)["Tienda"][0]
        destino = ORDENADOS / f"{MES}_{limpiar(tienda.replace('Tienda PyHero ', ''))}.xlsx"
        ORDENADOS.mkdir(exist_ok=True)
        if destino.exists():
            print(f"   ¡Ojo! {destino.name} ya existe: no lo toco")
            continue
        shutil.move(archivo, destino)


def juntar():
    tablas = [pd.read_excel(archivo) for archivo in ORDENADOS.glob(f"{MES}_*.xlsx")]
    todo = pd.concat(tablas)
    resumen = todo.groupby("Tienda")["Ventas"].sum().sort_values(ascending=False)
    REPORTE.mkdir(exist_ok=True)
    resumen.to_excel(REPORTE / f"consolidado_{MES}.xlsx")
    print(f"2. Juntar: {len(tablas)} tiendas, total ${resumen.sum():,}")
    return resumen


def hacer_pdf(resumen):
    nombres = [tienda.replace("Tienda PyHero ", "") for tienda in resumen.index]
    plt.figure(figsize=(10, 5))
    plt.bar(nombres, resumen.values, color="#2E7D32")
    plt.title(f"Ventas por tienda, {MES}")
    plt.xticks(rotation=30)
    plt.tight_layout()
    grafica = REPORTE / "grafica.png"
    plt.savefig(grafica, dpi=150)
    plt.close()

    pdf = FPDF(orientation="landscape")
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 24)
    pdf.cell(0, 15, f"Reporte de ventas {MES}", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 14)
    pdf.cell(0, 10, f"Total de las {len(resumen)} tiendas: ${resumen.sum():,}", align="C",
             new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 10, f"Primer lugar: {resumen.index[0]} (${resumen.iloc[0]:,})", align="C",
             new_x="LMARGIN", new_y="NEXT")
    pdf.image(grafica, x=28.5, y=48, w=240)
    nombre = REPORTE / f"reporte_{MES}.pdf"
    pdf.output(nombre)
    print(f"3. PDF: {nombre.name}")
    return nombre


def mandar(pdf):
    mensaje = EmailMessage()
    mensaje["Subject"] = f"Reporte de ventas {MES}"
    mensaje["From"] = "robot.pyhero@example.com"
    mensaje["To"] = "jefe@example.com"
    mensaje.set_content("¡Hola, jefe! Aquí va el reporte del mes, con la gráfica. Lo hice yo solito.\n"
                        "-- El robot de la oficina")
    mensaje.add_attachment(pdf.read_bytes(), maintype="application", subtype="pdf", filename=pdf.name)
    with smtplib.SMTP("localhost", 1025) as servidor:  # el servidor de prueba (Temporada 7, Episodio 4)
        servidor.send_message(mensaje)
    print(f"4. Correo: enviado a {mensaje['To']}")


ordenar()
resumen = juntar()
pdf = hacer_pdf(resumen)
mandar(pdf)
print("¡Listo! El robot terminó.")
