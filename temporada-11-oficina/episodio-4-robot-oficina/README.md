# Episodio 4: El robot de la oficina (Boss final)

Todo lo de la temporada en un solo script que trabaja solo: **ordena** los reportes (Episodio 1), los **junta**
(Episodio 2), hace un **reporte en PDF con la gráfica** (Episodio 3 y la Temporada 2) y lo **manda por correo**
con el PDF adjunto (Temporada 7, Episodio 4). Y después, Windows lo arranca solito el día 1 de cada mes.

Antes de empezar: `pip install pandas openpyxl matplotlib fpdf2 aiosmtpd`.

| Archivo | Qué hace |
| --- | --- |
| `reportes_tiendas/` | Los 10 Excel de noviembre, con los nombres revueltos (los mismos del Episodio 1) |
| `robot.py` | El robot: ordena, junta, hace el PDF con la gráfica y lo manda por correo (al servidor de prueba) |
| `boss_robot_perdido.py` | El Boss: el mismo robot con rutas relativas; a mano funciona… y con el Programador de tareas, no |
| `donde.py` | ¿Desde dónde me arrancaron? Imprime la carpeta de trabajo y la carpeta del script |
| `mision.py` | Misión resuelta: el robot anota cada corrida en `robot.log`, con fecha y hora (y si truena, por qué) |

## Cómo se corre

En **una** terminal, prende el servidor de correo de prueba y déjalo abierto (no manda nada a internet: solo
imprime lo que le llega):

```bash
python -m aiosmtpd -n -l localhost:1025
```

En **otra** terminal, corre el robot:

```text
> python robot.py
1. Ordenar: llegaron 10 reportes
2. Juntar: 10 tiendas, total $4,190,000
3. PDF: reporte_2026-11.pdf
4. Correo: enviado a jefe@example.com
¡Listo! El robot terminó.
```

En nuestra PC tardó 2.6 segundos (con todo y el arranque de Python). Deja:

```text
ordenados/2026-11_centro.xlsx … ordenados/2026-11_tijuana.xlsx   (los 10, con su nombre nuevo)
reporte/consolidado_2026-11.xlsx
reporte/grafica.png
reporte/reporte_2026-11.pdf                                      (hoja acostada: título, total y la gráfica)
```

Y en la terminal del servidor aparece el correo, con el PDF adjunto (recortado):

```text
---------- MESSAGE FOLLOWS ----------
Subject: Reporte de ventas 2026-11
From: robot.pyhero@example.com
To: jefe@example.com
...
¡Hola, jefe! Aquí va el reporte del mes, con la gráfica. Lo hice yo solito.
-- El robot de la oficina
...
Content-Type: application/pdf
Content-Transfer-Encoding: base64
Content-Disposition: attachment; filename="reporte_2026-11.pdf"

JVBERi0xLjMKJenr8b8KMSAwIG9iago8PAovQ291bnQgMQovS2lkcyBbMyAwIFJdCi9NZWRpYUJv
...
------------ END MESSAGE ------------
```

📅 `MES` es **el mes pasado**, contado desde el día en que corres el robot (el 1 de diciembre sale `2026-11`).
Si lo corres en otro mes, los nombres y el título dirán ese mes, aunque los Excel de ejemplo sean de noviembre.

Lo nuevo de este episodio:

```python
plt.savefig(grafica, dpi=150)                  # la gráfica se guarda como imagen…
pdf.image(grafica, x=28.5, y=48, w=240)        # …y se pega en el PDF (en milímetros)

mensaje.add_attachment(pdf.read_bytes(), maintype="application", subtype="pdf", filename=pdf.name)
```

## ⏰ Que Windows lo arranque solo: el Programador de tareas

**Con ventanas:** abre el *Programador de tareas* (búscalo en el menú Inicio) → **Crear tarea básica…**

1. Nombre: `Robot PyHero`.
2. Desencadenador: **Mensualmente** → todos los meses, día **1**, a las 9:00.
3. Acción: **Iniciar un programa**.
4. Programa o script: `python` · Agregar argumentos: la ruta completa de tu robot, entre comillas, por ejemplo
   `"C:\PyHero\episodio-4-robot-oficina\robot.py"`.
5. *Iniciar en (opcional)*: déjalo vacío… y lee el Boss de abajo. 👇

**Con un comando** (en una terminal):

```bash
schtasks /create /tn "Robot PyHero" /tr "python C:\PyHero\episodio-4-robot-oficina\robot.py" /sc monthly /d 1 /st 09:00
```

Para probarlo sin esperar al día 1: `schtasks /run /tn "Robot PyHero"`. Para borrarlo:
`schtasks /delete /tn "Robot PyHero"`.

⚠️ El día 1 el servidor de prueba tiene que estar prendido (o el robot truena; mira los errores). Para mandarlo de
verdad, cambia la parte del correo por la de `gmail.py` de la
[Temporada 7, Episodio 4](../../temporada-7-proyectos-rapidos/episodio-4-correo-reporte), con la contraseña en una
variable de entorno.

Si el Programador no encuentra `python`, pon la ruta completa: en una terminal, `where python` te la dice.

## 👾 El Boss final: el Robot Perdido

`boss_robot_perdido.py` usa rutas relativas, como los episodios 1, 2 y 3:

```python
ENTRADA = Path("reportes_tiendas")
ORDENADOS = Path("ordenados")
REPORTE = Path("reporte")
```

A mano funciona perfecto (la salida de arriba). Pero el Programador de tareas, si dejas vacío *Iniciar en*, arranca
tu script **desde `C:\Windows\System32`**. Nosotros lo arrancamos igual, desde System32
(`python C:\PyHero\episodio-4-robot-oficina\boss_robot_perdido.py`):

```text
1. Ordenar: llegaron 0 reportes
Traceback (most recent call last):
  File "C:\PyHero\episodio-4-robot-oficina\boss_robot_perdido.py", line 92, in <module>
    resumen = juntar()
              ^^^^^^^^
  File "C:\PyHero\episodio-4-robot-oficina\boss_robot_perdido.py", line 43, in juntar
    todo = pd.concat(tablas)
           ^^^^^^^^^^^^^^^^^
  ...
ValueError: No objects to concatenate
```

¿**Cero** reportes? ¡Si ahí están los 10! `donde.py` lo explica. A mano:

```text
Carpeta de trabajo: C:\PyHero\episodio-4-robot-oficina
Carpeta del script: C:\PyHero\episodio-4-robot-oficina
¿Veo los reportes? True
```

Arrancado desde System32:

```text
Carpeta de trabajo: C:\Windows\System32
Carpeta del script: C:\PyHero\episodio-4-robot-oficina
¿Veo los reportes? False
```

Una ruta relativa como `Path("reportes_tiendas")` se busca en la **carpeta de trabajo** (desde donde te
arrancaron), no en la carpeta del script. En System32 no hay ninguna carpeta `reportes_tiendas`, así que `glob`
no encuentra nada (sin error), y el robot truena después, al querer juntar cero tablas.

El arreglo, en `robot.py`: todas las rutas salen de **la carpeta del script**, que no cambia la arranque quien la
arranque:

```python
CARPETA = Path(__file__).parent
ENTRADA = CARPETA / "reportes_tiendas"
ORDENADOS = CARPETA / "ordenados"
REPORTE = CARPETA / "reporte"
```

Arrancado desde System32, `robot.py` ya hace todo: los mismos 4 pasos, el PDF y el correo.

(Otra forma de arreglarlo es llenar *Iniciar en* con la carpeta del robot. Pero con `Path(__file__).parent` tu
script funciona lo arranque quien lo arranque.)

## Errores reales que te puedes encontrar

| Lo que ves | Por qué | El arreglo |
| --- | --- | --- |
| `ValueError: No objects to concatenate` (después de `llegaron 0 reportes`) | El Boss: el script corrió desde otra carpeta y las rutas relativas no encuentran nada | `CARPETA = Path(__file__).parent` y todas las rutas a partir de ahí |
| `ConnectionRefusedError: [WinError 10061] No se puede establecer una conexión ya que el equipo de destino denegó expresamente dicha conexión` | El servidor de correo de prueba no está prendido | Préndelo en otra terminal: `python -m aiosmtpd -n -l localhost:1025` |
| `1. Ordenar: llegaron 0 reportes`, pero sí termina | No es error: ya lo habías corrido y los 10 Excel ya están en `ordenados/`; el robot junta los de `ordenados/` del mes | Nada (el mes que entra llegan reportes nuevos a `reportes_tiendas/`) |

## Misión resuelta

`mision.py` agrega `anotar()`, que escribe una línea en `robot.log` (en la carpeta del robot) con la fecha y la
hora; con `"a"` cada corrida se agrega al final, sin borrar las anteriores. Y con `try` / `except`, si el robot
truena, el log dice por qué (cuando el Programador de tareas lo corre, no hay terminal donde ver el error).

Dos corridas con el servidor prendido (arrancado desde System32):

```text
2026-12-16 16:03:54  Empiezo
2026-12-16 16:03:55  Listo: reporte_2026-11.pdf enviado, total $4,190,000
2026-12-16 16:03:56  Empiezo
2026-12-16 16:03:57  Listo: reporte_2026-11.pdf enviado, total $4,190,000
```

Y una con el servidor apagado:

```text
2026-12-16 16:04:00  Empiezo
2026-12-16 16:04:05  ERROR: ConnectionRefusedError(10061, 'No se puede establecer una conexión ya que el equipo de destino denegó expresamente dicha conexión', None, 10061, None)
```
