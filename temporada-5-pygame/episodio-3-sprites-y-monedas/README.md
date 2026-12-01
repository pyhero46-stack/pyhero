# Episodio 3: sprites, monedas y choques

| Archivo | Qué hace |
| --- | --- |
| `monedas.py` | El código del video: PyHero (ya con su dibujo) atrapa una moneda y suma puntos. Trae al Boss: la moneda nunca se va y suma 60 puntos por segundo |
| `monedas_sin_fantasma.py` | Boss derrotado: al atraparla, la moneda se va a otro lugar al azar |
| `mision.py` | Misión resuelta: las monedas caen del cielo, y si llegan al suelo regresan arriba |
| `pyhero.png`, `moneda.png` | Los sprites: el dibujo de PyHero (60 x 80 pixeles) y el de la moneda (40 x 40) |

Córrelo **desde esta carpeta** (los `.png` tienen que estar junto al `.py`):

```text
> python monedas.py
```

Muévete con ← y →. Para salir, la X de la ventana.

## Sprites: el dibujo de tu personaje

Un sprite es una imagen del juego, un `.png` hecho de pixeles. Lo cargas una vez, antes del loop:

```python
img_heroe = pygame.image.load("pyhero.png")
heroe = img_heroe.get_rect(x=370, y=480)
```

`get_rect()` te da el `Rect` del tamaño de la imagen (su "cajita"), y con `x=` y `y=` le dices dónde empieza.
Desde ahí todo es como en el Episodio 2: mueves el `Rect`, y la imagen se dibuja donde esté el `Rect`.

```python
pantalla.blit(img_heroe, heroe)   # pega la imagen en la pantalla, en el lugar del Rect
```

## Al azar: `random.randint`

```python
moneda = img_moneda.get_rect(x=random.randint(0, 760), y=520)
```

`random.randint(0, 760)` da un entero al azar entre 0 y 760 (los dos incluidos). ¿Por qué 760 y no 800? Porque la
moneda mide 40 de ancho: si su `x` fuera 790, se saldría de la pantalla.

## Choques: `colliderect`

```python
if heroe.colliderect(moneda):
    puntos += 1
```

`colliderect` te dice `True` si las cajitas de los dos `Rect` se enciman, y `False` si no.

## El marcador

```python
fuente = pygame.font.Font(None, 50)  # None = la letra que trae Pygame, de tamaño 50
marcador = fuente.render(f"Puntos: {puntos}", True, (255, 255, 255))
pantalla.blit(marcador, (20, 20))
```

`render` convierte el texto en una imagen (`True` = bordes suaves), y esa imagen también se pega con `blit`.

## 👻 El Boss: las Monedas Fantasma

En `monedas.py`, cuando PyHero toca la moneda… los puntos se disparan: 60 por segundo, 318 por una sola moneda. Y la
moneda no se va. El loop da 60 vueltas por segundo, y en cada vuelta PyHero sigue encima de la moneda: otro punto.

La solución, una línea: al atraparla, mándala a otro lugar al azar.

```python
if heroe.colliderect(moneda):
    puntos += 1
    moneda.x = random.randint(0, 760)  # ¡a otro lugar al azar!
```

## Errores comunes

| Error | Solución |
| --- | --- |
| `FileNotFoundError: No file 'pyhero.png' found in working directory '...'` | Pygame busca la imagen en la carpeta desde donde corres el programa. Entra a esta carpeta (`cd`) antes de `python monedas.py`, o revisa que el nombre esté bien escrito |
| `TypeError: text must be a unicode or bytes` | A `render` le pasaste un número: conviértelo en texto, `f"Puntos: {puntos}"` |
| `TypeError: function missing required argument 'color' (pos 3)` | A `render` le falta el color: `fuente.render("Hola", True, (255, 255, 255))` |
| `TypeError: Argument must be rect style object` | A `colliderect` le pasaste la imagen: va el `Rect`, `heroe.colliderect(moneda)`, no `img_moneda` |
| `TypeError: argument 1 must be pygame.surface.Surface, not pygame.rect.Rect` | El `blit` va al revés: primero la imagen y luego el lugar, `pantalla.blit(img_heroe, heroe)` |
| `TypeError: get_rect only accepts keyword arguments` | Ponle nombre a los números: `get_rect(x=370, y=480)`, no `get_rect(370, 480)` |
| `pygame.error: font not initialized` | Creaste la fuente antes de `pygame.init()`: va después |
| PyHero sale arriba de todo, en la esquina | Te faltó el `x=` y `y=` en `get_rect()`: sin ellos, el `Rect` empieza en `(0, 0)` |
| La moneda tapa a PyHero | El orden del `blit` importa: lo último que pegas queda encima. Primero la moneda, luego PyHero |
| En Windows funciona y en Mac o Linux no encuentra `PyHero.png` | En Mac y Linux las mayúsculas cuentan: el archivo se llama `pyhero.png`, todo en minúsculas |
