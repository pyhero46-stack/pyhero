import smtplib
from email.message import EmailMessage

# Antes, en OTRA terminal, prende el servidor de prueba:  python -m aiosmtpd -n -l localhost:1025

mensaje = EmailMessage()
mensaje["Subject"] = "Reporte de ventas PyHero"
mensaje["From"] = "centro.de.mando@example.com"
mensaje["To"] = "jefe@example.com"
mensaje.set_content("¡Hola, jefe! Te mando el reporte de ventas de las Tiendas PyHero.")

with open("ventas.xlsx", "rb") as archivo:  # "rb": leerlo en bytes (un Excel no es texto)
    mensaje.add_attachment(archivo.read(), maintype="application", subtype="octet-stream",
                           filename="ventas.xlsx")

with smtplib.SMTP("localhost", 1025) as servidor:  # el servidor de prueba, en tu PC
    servidor.send_message(mensaje)
print("¡Correo enviado!")
