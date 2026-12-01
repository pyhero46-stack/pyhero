# Episodio 4: Boss final, tu propio juego

| Archivo | Qué hace |
| --- | --- |
| `juego_sin_fin.py` | El código del video: monedas y bugs que caen, con sonidos. Trae al Boss: el juego nunca se gana ni se pierde |
| `juego.py` | Boss derrotado, **el juego completo**: 3 vidas, GAME OVER y Enter para jugar otra vez |
| `mision.py` | Misión resuelta: cada 10 puntos, los bugs caen más rápido |
| `pyhero.png`, `moneda.png`, `bug.png` | Los sprites (hechos para este curso: úsalos en tus juegos) |
| `moneda.wav`, `golpe.wav` | Los sonidos 8-bit, hechos con Python |

Córrelo **desde esta carpeta** (las imágenes y los sonidos tienen que estar junto al `.py`):

```text
> python juego.py
```

Atrapa las monedas con ← y →, y esquiva los bugs. Si te pegan tres, GAME OVER: Enter para jugar otra vez.

## Una lista de bugs

```python
bugs = []  # una lista con 3 bugs
for i in range(3):
    bug = img_bug.get_rect()
    mandar_arriba(bug)
    bugs.append(bug)
```

Los tres bugs viven en una lista. En el loop, un `for` los mueve a todos, revisa si chocan con PyHero y los dibuja:

```python
for bug in bugs:
    bug.y += 5
```

¿Quieres 5 bugs? Cambia el `range(3)` por `range(5)`. Nada más.

## Una función para no repetir

```python
def mandar_arriba(cosa):
    """Manda una moneda o un bug arriba de la pantalla, en un lugar al azar."""
    cosa.x = random.randint(0, 800 - cosa.width)
    cosa.y = random.randint(-300, -cosa.height)
```

La moneda y los bugs hacen lo mismo cuando los atrapas o llegan al suelo: regresan arriba. La `y` negativa es
**arriba de la pantalla**, donde no se ve: así cada uno tarda distinto en aparecer.

## Sonidos

```python
sonido_moneda = pygame.mixer.Sound("moneda.wav")
sonido_moneda.play()
```

Se carga una vez, antes del loop, y suena con `.play()` cada vez que atrapas una moneda.

## 👾 El Boss: el Juego Sin Fin

En `juego_sin_fin.py`, un bug te pega… suena el golpe, y ya. Nunca pierdes, nunca ganas: no es un juego, es un
protector de pantalla. Para que sea un juego de verdad, `juego.py` agrega:

1. **Vidas:** `vidas = 3`, y cada golpe hace `vidas -= 1`.
2. **Solo se juega con vidas:** todo lo que mueve el juego va dentro de `if vidas > 0:`.
3. **GAME OVER:** si `vidas <= 0`, se dibuja el letrero. (Con `<=` y no `==`: si dos bugs te pegan en el mismo cuadro con una sola vida, `vidas` queda en -1, y con `== 0` el juego se quedaría congelado.)
4. **Jugar otra vez:** con Enter se llama a `reiniciar()`, que manda los bugs arriba y regresa 0 puntos y 3 vidas.

```python
def reiniciar():
    """Todo como al principio: los bugs arriba, 0 puntos y 3 vidas."""
    for bug in bugs:
        mandar_arriba(bug)
    return 0, 3

puntos, vidas = reiniciar()   # la función regresa dos valores: se reparten en dos variables
```

## Hazlo tuyo

Ya es tu juego: cámbialo. Más bugs (`range(5)`), una moneda que valga 5 puntos, otro color de fondo, tu propio
dibujo en `pyhero.png` (cualquier editor de pixel art sirve), un récord que no se borre al reiniciar…

## Errores comunes

| Error | Solución |
| --- | --- |
| `FileNotFoundError: No file 'moneda.wav' found in working directory '...'` | Los `.wav` y los `.png` tienen que estar en la carpeta desde donde corres el juego: entra a esta carpeta (`cd`) antes de `python juego.py` |
| `pygame.error: mixer not initialized` | Tu compu no tiene salida de audio (o está ocupada). Conecta bocinas o audífonos; o, para jugar sin sonido, borra las líneas de `mixer.Sound` y `.play()` |
| `AttributeError: 'pygame.event.Event' object has no attribute 'key'` | Revisaste `evento.key` en un evento que no es de teclado (como `QUIT`). Primero pregunta `evento.type == pygame.KEYDOWN`, y luego `evento.key` |
| `TypeError: cannot unpack non-iterable NoneType object` | A `reiniciar()` le falta el `return 0, 3`: sin `return`, la función regresa `None` y no hay qué repartir en `puntos, vidas` |
| `ValueError: not enough values to unpack (expected 3, got 2)` | La función regresa 2 valores y los repartes en 3 variables (o al revés): tienen que ser los mismos |
| `TypeError: list.append() takes exactly one argument (2 given)` | `append` agrega **una** cosa a la lista: `bugs.append(bug)` |
| `ValueError: empty range in randint(0, -10)` | El primer número de `randint` tiene que ser el chico: `randint(-300, -45)`, no `randint(-45, -300)` |
| Después del GAME OVER, Enter no hace nada | El `if` del Enter va **dentro** del `for evento in pygame.event.get()`, junto al de `QUIT` |
| En el GAME OVER los bugs siguen cayendo | Lo que mueve el juego (flechas, moneda, bugs) va dentro de `if vidas > 0:`, con sangría |
| Pierdes las 3 vidas de un solo golpe | Al chocar, manda el bug arriba (`mandar_arriba(bug)`): si se queda encima de PyHero, te quita una vida en cada cuadro |
