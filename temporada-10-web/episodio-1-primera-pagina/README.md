# Episodio 1: Tu primera página web

| Archivo | Qué hace |
| --- | --- |
| `hola.py` | La página más chiquita: una ruta (`/`) que contesta "¡Hola desde Python!" |
| `app.py` | La página de inicio del Centro de Mando: el ranking de las 10 Tiendas PyHero, leído de `pyhero.db` |
| `boss_servidor_dormido.py` | El Boss: el mismo `app.py`, pero con `app.run()` sin `debug=True` |
| `mision.py` | Misión resuelta: una ruta `/acerca` y un enlace para ir y regresar |
| `pyhero.db` | La base de las Tiendas PyHero (la misma de la Temporada 6) |

## Antes de empezar

```bash
pip install flask
```

## Cómo se corre

```bash
python app.py
```

La terminal se queda "pensando": es el servidor, esperando a que alguien le pida una página.

```text
 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
 * Restarting with stat
 * Debugger is active!
 * Debugger PIN: •••-•••-•••
```

Abre **http://127.0.0.1:5000** en tu navegador. Cada vez que recargas, el servidor lo anota:

```text
127.0.0.1 - - [16/Dec/2026 10:56:29] "GET / HTTP/1.1" 200 -
127.0.0.1 - - [16/Dec/2026 10:56:29] "GET /favicon.ico HTTP/1.1" 404 -
```

- `127.0.0.1` es tu propia computadora, y `5000` es el puerto (la "puerta" por donde entra el navegador).
- `GET /` quiere decir "dame la página `/`", y `200` quiere decir "aquí está".
- El `404` del `favicon.ico` es el navegador pidiendo el iconito de la pestaña, que no tenemos. No pasa nada.

Para apagar el servidor: **Ctrl + C** en la terminal.

## 👾 El Boss: el Servidor Dormido

Con `boss_servidor_dormido.py` corriendo, cambia el título por `Centro de Mando PyHero 🏆`, guarda y recarga el
navegador… y la página sigue igual. Lo probamos de verdad: **20 recargas en 10 segundos y el trofeo nunca salió.**
El servidor ya había leído tu código al prender y no se entera de los cambios hasta que lo apagas y lo vuelves a
prender.

El arreglo es `app.run(debug=True)`: el servidor vigila tus archivos y se reinicia solo cuando guardas.

```text
 * Detected change in '…\\app.py', reloading
 * Restarting with stat
```

Con `debug=True`, el trofeo salió en menos de un segundo.

⚠️ `debug=True` es para cuando estás programando en tu compu. Nunca lo dejes prendido en una página pública:
el modo debug deja que quien vea un error ejecute código en tu servidor.

## Errores reales que te puedes encontrar

| Lo que ves | Por qué | El arreglo |
| --- | --- | --- |
| `ModuleNotFoundError: No module named 'flask'` | No has instalado Flask | `pip install flask` |
| La página dice **Internal Server Error** (500) y la terminal: `TypeError: The view function for 'inicio' did not return a valid response. The function either returned None or ended without a return statement.` | A tu función le falta el `return` | Termina la función con `return pagina` |
| El navegador dice que no se puede conectar | El servidor está apagado (o lo cerraste con Ctrl + C) | Vuelve a correr `python app.py` |

## Misión resuelta

`mision.py` agrega una ruta `/acerca` con tu nombre y lo que hace tu Centro de Mando, y un enlace en cada página
para ir y regresar:

```python
@app.route("/acerca")
def acerca():
    pagina = "<h1>Acerca de</h1>"
    pagina += "<p>Hecho por: PyHero</p>"
    ...
```
