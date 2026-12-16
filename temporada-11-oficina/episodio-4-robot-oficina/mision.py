# Misión resuelta: el robot anota cada corrida en robot.log, con fecha y hora (y si truena, por qué)
# Antes, en OTRA terminal, prende el servidor de prueba:  python -m aiosmtpd -n -l localhost:1025
import shutil
import smtplib
from datetime import date, datetime, timedelta
from email.message import EmailMessage
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
import pandas as pd
from fpdf import FPDF

matplotlib.use("Agg")  # la gráfica se dibuja sin abrir ventanas: el robot trabaja solo

MES = (date.today().replace(day=1) - timedelta(days=1)).strftime("%Y-%m")  # el mes pasado
CARPETA = Path(__file__).parent  # la carpeta de robot.py, lo arranque quien lo arranque
ENTRADA = CARPETA / "reportes_tiendas"
ORDENADOS = CARPETA / "ordenados"
REPORTE = CARPETA / "reporte"


def anotar(texto):
    with open(CARPETA / "robot.log", "a", encoding="utf-8") as log:  # "a": agrega al final, no borra
        log.write(f"{datetime.now():%Y-%m-%d %H:%M:%S}  {texto}\n")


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


anotar("Empiezo")
try:
    ordenar()
    resumen = juntar()
    pdf = hacer_pdf(resumen)
    mandar(pdf)
    anotar(f"Listo: {pdf.name} enviado, total ${resumen.sum():,}")
    print("¡Listo! El robot terminó.")
except Exception as error:
    anotar(f"ERROR: {error!r}")
    raise
