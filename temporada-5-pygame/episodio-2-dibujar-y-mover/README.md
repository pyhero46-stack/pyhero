# Episodio 2: dibujar y mover

| Archivo | Qué hace |
| --- | --- |
| `mover.py` | El código del video: PyHero (un cuadro amarillo con ojos) se mueve con las flechas. Trae al Boss: si no sueltas la flecha, se sale de la pantalla y no regresa |
| `mover_con_limites.py` | Boss derrotado: dos `if` lo detienen en las orillas |
| `mision.py` | Misión resuelta: se mueve con las cuatro flechas y hay un sol en la esquina |

Córrelo desde esta carpeta:

```text
> python mover.py
```

Muévelo con ← y →. Para salir, la X de la ventana.

## Las coordenadas: la `y` crece hacia abajo

La esquina de arriba a la izquierda de la ventana es el `(0, 0)`. La `x` crece hacia la derecha (hasta 800) y la
`y` crece **hacia abajo** (hasta 600), al revés que en la clase de mate. El centro de la ventana es `(400, 300)`.

```python
heroe = pygame.Rect(375, 450, 50, 50)  # x, y, ancho, alto
```

Un `Rect` es un rectángulo: `x` y `y` son su esquina de arriba a la izquierda. También sabe sus orillas:
`heroe.left`, `heroe.right`, `heroe.top`, `heroe.bottom`, y su centro, `heroe.center`.

## Dibujar

```python
pygame.draw.rect(pantalla, (255, 200, 0), heroe)                          # dónde, color, rectángulo
pygame.draw.circle(pantalla, (0, 0, 0), (heroe.x + 15, heroe.y + 18), 5)  # dónde, color, centro, radio
```

Los ojos se dibujan a partir de `heroe.x` y `heroe.y`: cuando PyHero se mueve, los ojos se mueven con él.
El orden importa: lo que dibujas después queda encima (primero el fondo, luego el cuerpo, luego los ojos).

## Mover

```python
teclas = pygame.key.get_pressed()
if teclas[pygame.K_LEFT]:
    heroe.x -= velocidad
if teclas[pygame.K_RIGHT]:
    heroe.x += velocidad
```

`key.get_pressed()` te dice qué teclas están apretadas **en este cuadro**. Mientras sostienes la flecha, PyHero
avanza `velocidad` pixeles en cada vuelta del loop: con `velocidad = 5` y 60 cuadros por segundo, son 300 pixeles
por segundo.

## 🏃 El Boss: el Personaje Fugitivo

Sin límites, si sostienes → PyHero llega a la orilla… y sigue: `heroe.x` vale 900, 1000, 1275… Se fue de la
pantalla y no regresa. La solución, dos `if` antes de dibujar:

```python
if heroe.left < 0:
    heroe.left = 0
if heroe.right > 800:
    heroe.right = 800
```

El atajo: `heroe.clamp_ip(pantalla.get_rect())` lo mete dentro de la pantalla por los cuatro lados (lo usa la
misión).

## Errores comunes

| Error | Solución |
| --- | --- |
| `TypeError: function missing required argument 'radius' (pos 4)` | A `draw.circle` le falta el radio: `pygame.draw.circle(pantalla, color, (x, y), 5)` |
| `TypeError: rect argument is invalid` | A `draw.rect` le pasaste los números sueltos: ponle el `Rect` o una tupla, `(375, 450, 50, 50)` |
| `TypeError: Argument must be rect style object` | Al `Rect` le faltan números: son cuatro, `x, y, ancho, alto` |
| `AttributeError: module 'pygame' has no attribute 'K_left'` | Las teclas van en mayúsculas: `pygame.K_LEFT`, `pygame.K_RIGHT`, `pygame.K_UP`, `pygame.K_DOWN` |
| PyHero no se mueve con `velocidad = 0.5` | El `Rect` solo guarda enteros: 375 + 0.5 se queda en 375. Usa enteros (1, 2, 5…) |
| PyHero se mueve, pero deja una raya amarilla | Falta `pantalla.fill(...)` al principio del dibujo: sin él, los dibujos viejos se quedan |
| Avanza un pasito por cada vez que aprietas la flecha | Usaste `KEYDOWN` en el `for` de eventos: eso pasa una vez por apretón. Para moverte mientras la sostienes, usa `key.get_pressed()` |
| Los ojos se quedan en su lugar y el cuerpo se va | Dibuja los ojos con `heroe.x + ...` y `heroe.y + ...`, no con números fijos |
