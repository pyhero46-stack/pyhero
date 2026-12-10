# Episodio 4: Manda tu reporte por correo

| Archivo | Qué hace |
| --- | --- |
| `correo.py` | El código del video: manda un correo con `ventas.xlsx` adjunto al **servidor de prueba** de tu PC |
| `boss_contrasena_expuesta.py` | El Boss: manda el correo por Gmail… con la contraseña escrita en el código (¡no lo subas así!) |
| `gmail.py` | El arreglo: la contraseña se lee de una **variable de entorno**, fuera del código |
| `mision.py` | Misión resuelta: el clima del día (Episodio 1) por correo |
| `ventas.xlsx` | El reporte del Centro de Mando (Temporada 6, Episodio 4), para adjuntarlo |

`smtplib` y `email` ya vienen con Python. Para el servidor de prueba instala (solo una vez):

```bash
pip install aiosmtpd
```

## 1. Practica con el servidor de prueba (no manda nada a internet)

En **una** terminal, prende el servidor y déjalo abierto:

```bash
python -m aiosmtpd -n -l localhost:1025
```

En **otra** terminal, corre el programa:

```text
> python correo.py
¡Correo enviado!
```

Y en la terminal del servidor aparece el correo que le llegó (recortado):

```text
---------- MESSAGE FOLLOWS ----------
Subject: Reporte de ventas PyHero
From: centro.de.mando@example.com
To: jefe@example.com
...
¡Hola, jefe! Te mando el reporte de ventas de las Tiendas PyHero.
...
Content-Disposition: attachment; filename="ventas.xlsx"

UEsDBBQAAAAIAAAAPwBQbazVVgEAABgFAAATAAAAW0NvbnRlbnRfVHlwZXNdLnhtbMWUy27CMBBF
...
------------ END MESSAGE ------------
```

El Excel viaja convertido en letras (se llama *base64*); tu programa de correo lo vuelve a convertir en Excel.
Para apagar el servidor: `Ctrl + C`.

## 2. Gmail de verdad: la contraseña de aplicación

Gmail no te deja entrar con tu contraseña normal desde un programa: necesitas una **contraseña de aplicación**
(16 letras que Google te da solo para tu programa).

1. En tu Cuenta de Google → **Seguridad**, activa la **Verificación en dos pasos** (si no la tienes).
2. Entra a [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords), ponle un nombre
   (por ejemplo "PyHero") y copia las 16 letras.
3. En `gmail.py`, cambia `CORREO` por tu correo.

## 👾 El Boss: la Contraseña Expuesta

`boss_contrasena_expuesta.py` funciona… pero la contraseña está escrita en el código. Si lo subes a GitHub,
**cualquiera la puede leer** y mandar correos con tu cuenta.

El arreglo (`gmail.py`): la contraseña vive en una **variable de entorno**, en tu computadora, no en el código.

```python
CONTRASENA = os.environ.get("CONTRASENA_GMAIL")  # None si no existe
```

Créala en la terminal (PowerShell) y corre el programa en esa misma terminal:

```powershell
$env:CONTRASENA_GMAIL = "abcd efgh ijkl mnop"
python gmail.py
```

Eso dura mientras la terminal esté abierta. Para que se quede guardada (en las terminales que abras después):
`setx CONTRASENA_GMAIL "abcd efgh ijkl mnop"`. En Mac o Linux: `export CONTRASENA_GMAIL="abcd efgh ijkl mnop"`.

⚠️ Si ya subiste una contraseña a GitHub, **bórrala en Google** (en la misma página de contraseñas de aplicación)
y crea otra: borrarla del código no basta, porque se queda en el historial.

## Errores comunes

| Error | Solución |
| --- | --- |
| `ConnectionRefusedError: [WinError 10061] ...` | El servidor de prueba no está prendido: córrelo en otra terminal (`python -m aiosmtpd -n -l localhost:1025`) |
| `No module named aiosmtpd` | Instálalo: `pip install aiosmtpd` |
| `FileNotFoundError: ... 'ventas.xlsx'` | Corre el programa en la carpeta donde está `ventas.xlsx` (o copia ahí el de tu reporte del Centro de Mando) |
| `Falta la contraseña: crea la variable de entorno CONTRASENA_GMAIL` | Créala con `$env:CONTRASENA_GMAIL = "..."` en la **misma** terminal donde corres `python gmail.py` |
| `smtplib.SMTPAuthenticationError: (535, ... Username and Password not accepted ...)` | Usa la contraseña de **aplicación** (16 letras), no tu contraseña normal; y revisa que `CORREO` sea tu correo |
| El correo de Gmail no aparece | Revisa la carpeta de **Spam** |
