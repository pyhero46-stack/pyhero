# Episodio 2: La carrera de velocidad

| Archivo | Qué hace |
| --- | --- |
| `primos.py`, `primos.js`, `primos.cs`, `Primos.java`, `primos.c` | El mismo programa en los 5 lenguajes: cuenta los números primos menores que 2,000,000 y se cronometra **por dentro** |
| `boss_tramposo.py` | El Boss: mide a C# con un reloj de **afuera**, y una sola vez |
| `carrera.py` | El arreglo: el juez de la carrera. Corre a cada lenguaje 5 veces, lee el reloj de adentro y saca la mediana |
| `mision.py`, `mision.c` | Misión resuelta: la carrera hasta 5,000,000 |

## La carrera

Los cinco usan el **mismo** algoritmo: para cada número, prueban si algún divisor desde 2 hasta su raíz lo divide.
Los cinco encuentran **148,933** primos. Cada uno se cronometra por dentro, con el reloj de su lenguaje:

| Lenguaje | Reloj | Mediana de 5 corridas |
| --- | --- | --- |
| Python 3.14 | `time.perf_counter()` | **10.78 s** |
| JavaScript (Node 24) | `performance.now()` | **0.25 s** |
| C# (.NET 10) | `Stopwatch` | **0.34 s** |
| Java (Temurin 25) | `System.nanoTime()` | **0.25 s** |
| C (gcc 16, `-O2`) | `clock()` | **0.25 s** |

Medido en nuestra PC (Ryzen 5 5600G) con `python carrera.py`. En la tuya los números van a ser otros, pero el orden
casi siempre es el mismo.

### ¿Por qué Python tarda 40 veces más?

- **C** se compiló completo antes de correr (y `-O2` le pide a gcc que lo optimice): la computadora corre ceros y
  unos directo.
- **JavaScript, C# y Java** se dan cuenta de que el ciclo se repite millones de veces y lo compilan "al vuelo"
  mientras corre. Por eso quedan casi empatados con C.
- **Python** va interpretando el ciclo, vuelta por vuelta. Es más lento… pero lo escribiste más rápido. Y cuando
  necesitas velocidad, Python usa bibliotecas que por dentro están hechas en C (como Pandas).

## 👾 El Boss: el Benchmark Tramposo

Medir mal es muy fácil. `boss_tramposo.py` mide a C# con un reloj de **afuera**, y una sola vez. Lo corrimos tres
veces seguidas, la primera "en frío" (como recién prendida la PC):

```text
> python boss_tramposo.py
Primos: 148933
Tiempo: 0.33 s
Reloj de afuera: 2.22 s      ← 1.ª vez: dotnet run compila antes de correr

Reloj de afuera: 0.83 s      ← 2.ª vez
Reloj de afuera: 0.58 s      ← 3.ª vez
```

El reloj de afuera mide también el arranque y la compilación, no solo el cálculo. Y una sola corrida engaña:
Python, en 5 corridas, tardó entre 10.36 y 11.24 segundos.

El arreglo, en `carrera.py`:

1. El reloj va **por dentro** del programa, solo alrededor del cálculo.
2. **5 corridas** de cada uno.
3. Te quedas con la **mediana** (la de en medio), que no se deja engañar por una corrida rara.

```bash
javac Primos.java
gcc -O2 primos.c -o primos
python carrera.py
```

```text
Python     [10.78, 11.24, 10.91, 10.64, 10.36]  mediana: 10.78 s
JavaScript [0.25, 0.25, 0.25, 0.25, 0.25]  mediana: 0.25 s
C#         [0.34, 0.32, 0.34, 0.34, 0.34]  mediana: 0.34 s
Java       [0.25, 0.25, 0.25, 0.25, 0.25]  mediana: 0.25 s
C          [0.26, 0.25, 0.25, 0.25, 0.25]  mediana: 0.25 s
```

Python tarda más de un minuto en total (5 corridas de 10 segundos): ten paciencia.

## Misión resuelta

Cambia el 2,000,000 por 5,000,000. ¿Quién crece más?

| Lenguaje | Hasta 2,000,000 | Hasta 5,000,000 | Creció |
| --- | --- | --- | --- |
| Python | 10.78 s | 40.07 s | 3.7 veces |
| C | 0.25 s | 0.91 s | 3.6 veces |

Los dos crecen **casi igual**: el trabajo del algoritmo creció 3.7 veces, y eso no depende del lenguaje. Hay
348,513 primos antes de 5,000,000.

## Errores comunes

| Error | Solución |
| --- | --- |
| `FileNotFoundError: [WinError 2] El sistema no puede encontrar el archivo especificado` en `carrera.py` | No compilaste el de C: `gcc -O2 primos.c -o primos` |
| `IndexError: list index out of range` en `carrera.py` | Uno de los programas no imprimió `Tiempo:`. Casi siempre es Java sin compilar: `javac Primos.java`. Si no, corre ese programa solo para ver qué le pasa |
| C tarda más que en el video | ¿Compilaste con `-O2`? Sin él, gcc no optimiza |
| La primera corrida de C# tarda mucho más | Es normal: `dotnet run` compila la primera vez. Por eso se mide por dentro |
