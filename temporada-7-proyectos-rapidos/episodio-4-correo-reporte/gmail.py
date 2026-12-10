import os
import smtplib
from email.message import EmailMessage

CORREO = "tu.correo@gmail.com"  # cámbialo por el tuyo
CONTRASENA = os.environ.get("CONTRASENA_GMAIL")  # la contraseña vive FUERA del código

if not CONTRASENA:
    print("Falta la contraseña: crea la variable de entorno CONTRASENA_GMAIL")
    exit()

mensaje = EmailMessage()
mensaje["Subject"] = "Reporte de ventas PyHero"
mensaje["From"] = CORREO
mensaje["To"] = CORREO  # te lo mandas a ti mismo
mensaje.set_content("¡Hola! Te mando el reporte de ventas de las Tiendas PyHero.")

with open("ventas.xlsx", "rb") as archivo:
    mensaje.add_attachment(archivo.read(), maintype="application", subtype="octet-stream",
                           filename="ventas.xlsx")

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as servidor:  # Gmail, con conexión segura
    servidor.login(CORREO, CONTRASENA)
    servidor.send_message(mensaje)
print("¡Correo enviado! Revisa tu Gmail")
