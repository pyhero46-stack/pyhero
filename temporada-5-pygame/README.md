# 🎮 Temporada 5: Tu propio videojuego con Pygame

Basta de reportes: esta temporada haces tu propio videojuego. PyHero atrapa monedas y esquiva bugs… y tú lo
programas, con **Pygame**. Solo necesitas lo de los Niveles 1 a 4 (variables, `if`, loops y funciones).

## Instalar

```text
pip install pygame-ce
```

`pygame-ce` es Pygame en la versión de la comunidad: se usa igualito (`import pygame`) y sí se instala en el Python
más nuevo (3.13 y 3.14). El `pygame` clásico no tiene instalador para Python 3.14, y ahí el `pip install pygame`
falla.

> ⚠️ No instales los dos: `pygame` y `pygame-ce` usan el mismo `import pygame` y se pisan. Si ya tenías `pygame`,
> quítalo primero con `pip uninstall pygame`.

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | Tu primera ventana: el game loop, los eventos y `pygame.QUIT` | [`episodio-1-primera-ventana`](episodio-1-primera-ventana) |
| 2 | Dibujar y mover: coordenadas, `Rect`, `draw.rect`/`draw.circle` y las flechas | [`episodio-2-dibujar-y-mover`](episodio-2-dibujar-y-mover) |
| 3 | Sprites, monedas y choques: `image.load`, `blit`, `random.randint`, `colliderect` y el marcador | [`episodio-3-sprites-y-monedas`](episodio-3-sprites-y-monedas) |
| 4 | Boss final, tu propio juego: una lista de bugs, sonidos, vidas, GAME OVER y `reiniciar()` | [`episodio-4-tu-propio-juego`](episodio-4-tu-propio-juego) |

Cada carpeta trae el código del video, listo para correr, y la misión resuelta.
