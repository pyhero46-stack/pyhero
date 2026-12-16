# Episodio 4: ¿Cuál elijo?

| Archivo | Qué hace |
| --- | --- |
| `tabla.py` | La tabla final de la temporada, con los datos reales de los episodios 1, 2 y 3, y quién gana en cada cosa |
| `boss_fanatico.py` | El Boss: el Fanático del Lenguaje. Para él, la respuesta siempre es Python |
| `elegir.py` | El arreglo: un diccionario con cada proyecto, su lenguaje y por qué |
| `mision.py` | Misión resuelta (un ejemplo): tu proyecto, tu lenguaje y por qué |

Este episodio es todo en Python: ya sabes leer los otros cuatro, pero el resumen lo escribimos en el lenguaje del
curso.

## La tabla final

```text
> python tabla.py
Lenguaje    Líneas Pasos  Carrera  Si algo sale mal
Python           4     1   10.78s  truena y te dice qué pasó
JavaScript       4     1    0.25s  sigue con NaN o undefined
C#               4     1    0.34s  truena y te dice qué pasó
Java             8     2    0.25s  truena y te dice qué pasó
C                9     2    0.25s  sigue con basura o se cierra

Menos líneas: Python, JavaScript, C#
Menos pasos:  Python, JavaScript, C#
Más rápidos:  JavaScript, Java, C
```

- **Líneas y pasos:** del Episodio 1 (el hola mundo).
- **Carrera:** del Episodio 2 (los primos hasta 2,000,000, mediana de 5 corridas en nuestra PC).
- **Si algo sale mal:** del Episodio 3 (`"mil"`, `10 / 0` y `lista[5]`).

## ¿Para qué sirve cada uno?

| Lenguaje | Donde brilla |
| --- | --- |
| Python | Datos (Pandas), gráficas, IA, automatizar cosas, scripts rápidos |
| JavaScript | Páginas web: es el lenguaje de los navegadores (y con Node, también servidores) |
| C# | Videojuegos con Unity, programas de Windows, servidores |
| Java | Apps de Android, sistemas grandes de empresas y bancos |
| C | Robots, chips pequeñitos (como Arduino), sistemas operativos: donde cada milisegundo cuenta |

## 👾 El Boss: el Fanático del Lenguaje

```text
> python boss_fanatico.py
Para analizar datos: Python
Para una página web: Python
Para un videojuego: Python
Para una app de Android: Python
Para un robot: Python
```

La función `el_mejor()` ni siquiera mira el proyecto: siempre contesta lo mismo. Se derrota con la tabla: Python
fue 43 veces más lento en la carrera, y el navegador no entiende Python. **No hay un lenguaje ganador: cada uno gana
en algo.**

El arreglo: un diccionario que sí mira el proyecto.

```text
> python elegir.py
Para analizar datos: Python (Pandas, gráficas e IA; lo escribes rapidísimo)
Para una página web: JavaScript (es el lenguaje de los navegadores)
Para un videojuego: C# (es el lenguaje de Unity)
Para una app de Android: Java (Android nació con Java)
Para un robot: C (el más rápido, y cabe en chips pequeñitos)
```

## Misión resuelta

Elige un lenguaje para un proyecto tuyo y explica por qué, en un `print`. Un ejemplo:

```text
> python mision.py
Mi proyecto: un bot que me avisa si va a llover
Mi lenguaje: Python, porque ya sé usar requests y la API del clima de la Temporada 7.
```

## Lo que te llevas

Variables, `if`, `for`, funciones, listas: lo que aprendiste en Python existe en los cinco. Cambian las llaves, el
punto y coma y los tipos, pero las ideas son las mismas. Por eso **el segundo lenguaje se aprende mucho más rápido
que el primero.**
