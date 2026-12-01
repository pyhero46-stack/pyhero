# Episodio 1: tu primera ventana

| Archivo | Qué hace |
| --- | --- |
| `primera_ventana.py` | Tu primera ventana: azul noche, con el título "Mi primer juego". Se cierra con la X |
| `ventana_congelada.py` | Boss: un loop que nunca escucha los eventos. La X no la cierra y Windows dice "No responde" |
| `mision.py` | Misión resuelta: tu título, tu color favorito y que también se cierre con Escape |

Córrelo desde esta carpeta:

```text
> python primera_ventana.py
pygame-ce 2.5.8 (SDL 2.32.10, Python 3.14.7)
```

(Los números de versión pueden cambiar según tu Python.) Se abre la ventana; le picas a la X y se cierra.

## El game loop

```python
corriendo = True
while corriendo:
    # 1. Escuchar: ¿qué hizo el jugador?
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:   # picó la X
            corriendo = False

    # 2. Dibujar: pintas la pantalla y la muestras
    pantalla.fill((30, 30, 60))
    pygame.display.flip()
    reloj.tick(60)                       # 60 cuadros por segundo
```

Un videojuego es como un cuadernito de dibujos que hojeas rápido: 60 dibujos por segundo. Para cada dibujo, el
juego **escucha** qué hizo el jugador, **actualiza** el mundo (eso viene en el Episodio 2) y **dibuja** la pantalla.

- `pygame.display.set_mode((800, 600))`: crea la ventana de 800 de ancho por 600 de alto.
- `pygame.display.set_caption("...")`: el título de la ventana (sin él, dice "pygame window").
- `pygame.event.get()`: todo lo que hizo el jugador desde la última vuelta (teclas, mouse, la X).
- `pantalla.fill((r, g, b))`: pinta toda la pantalla. Los colores van en RGB: rojo, verde y azul, de 0 a 255.
  `(255, 0, 0)` es rojo, `(0, 0, 0)` es negro, `(255, 255, 255)` es blanco.
- `pygame.display.flip()`: muestra lo que dibujaste, como voltear la hoja del cuaderno.
- `reloj.tick(60)`: espera lo necesario para ir a 60 cuadros por segundo (sin él, tu juego corre tan rápido como
  pueda y se come el procesador).

## 🧊 La regla: tu loop siempre escucha los eventos

Si el loop no llama a `pygame.event.get()`, Windows cree que tu programa se trabó: la ventana dice **"No responde"**
y la X no hace nada. Para cerrar la Ventana Congelada, cierra la terminal donde la corriste (en VS Code, el botón del
bote de basura de la terminal).

## Errores comunes

| Error | Solución |
| --- | --- |
| `ModuleNotFoundError: No module named 'pygame'` | Instálalo: `pip install pygame-ce` |
| `pip install pygame` falla con un error largo (en Python 3.14) | El `pygame` clásico no tiene instalador para 3.14: usa `pip install pygame-ce` |
| La ventana dice "No responde" y no se cierra | Le falta el `for evento in pygame.event.get():` dentro del loop. Ciérrala cerrando la terminal |
| La ventana se abre y se cierra de inmediato | Falta el `while`: sin el loop, el programa llega al final y se acaba |
| La ventana no se pinta de tu color | Falta `pygame.display.flip()`: dibujas, pero nunca lo muestras |
| `ValueError: invalid color (...)` | El color va como tupla de 3 números enteros entre 0 y 255: `(30, 30, 60)` |
| `pygame.error: video system not initialized` | Usaste Pygame después de `pygame.quit()`, o te faltó `pygame.init()` |
