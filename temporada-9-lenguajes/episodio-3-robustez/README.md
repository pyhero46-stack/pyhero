# Episodio 3: ¿Qué tan robusto es?

Le hacemos **cuatro maldades** al mismo programa en los 5 lenguajes. Un archivo por prueba y por lenguaje (si una
prueba truena, las de abajo ya no correrían):

| Prueba | Archivos |
| --- | --- |
| 1. Texto donde va un número: `"mil"` | `texto.py`, `texto.js`, `texto.cs`, `Texto.java`, `texto.c` |
| 2. Dividir entre cero | `division.py`, `division.js`, `division.cs`, `Division.java`, `division.c` |
| 3. Índice fuera de rango: el sexto de una lista de 3 | `indice.py`, `indice.js`, `indice.cs`, `Indice.java`, `indice.c` |
| 4. El Boss: `2147483647 + 1` | `vuelta.py`, `vuelta.js`, `vuelta.cs`, `Vuelta.java`, `vuelta.c` |
| El arreglo del Boss: un tipo más grande | `arreglo.js`, `arreglo.cs`, `Arreglo.java`, `arreglo.c` |
| Misión resuelta: `"5" + 3` | `mision.py`, `mision.js`, `mision.cs`, `Mision.java`, `mision.c` |

## Lo que pasó de verdad

| | `"mil"` | `10 / 0` | `lista[5]` | `2147483647 + 1` |
| --- | --- | --- | --- | --- |
| Python | 💥 `ValueError` | 💥 `ZeroDivisionError` | 💥 `IndexError` | ✅ `2147483648` |
| JavaScript | 😶 `NaN` | 😶 `Infinity` | 😶 `undefined` | ✅ `2147483648` |
| C# | 💥 `FormatException` | 💥 `DivideByZeroException` | 💥 `IndexOutOfRangeException` | ⚠️ `-2147483648` |
| Java | 💥 `NumberFormatException` | 💥 `ArithmeticException` | 💥 `ArrayIndexOutOfBoundsException` | ⚠️ `-2147483648` |
| C | 😶 `1` (`atoi("mil")` da 0) | 💀 se cierra sin decir nada | 😶 `-826534982` (basura) | ⚠️ `-2147483648` |

💥 truena y te dice qué pasó y en qué línea · 😶 sigue como si nada, con un valor raro · 💀 se muere en silencio ·
⚠️ da un resultado equivocado sin avisar.

¿Tronar es malo? **No**: tronar con un mensaje claro es lo más seguro. Lo peligroso es seguir como si nada con un
`NaN`, un `undefined` o un número basura, porque el error aparece mucho después, lejos de donde nació.

Algunos mensajes reales:

```text
> python texto.py
ValueError: invalid literal for int() with base 10: 'mil'

> dotnet run division.cs
Unhandled exception. System.DivideByZeroException: Attempted to divide by zero.
   at Program.<Main>$(String[] args) in division.cs:line 2

> java Indice
Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: Index 5 out of bounds for length 3
	at Indice.main(Indice.java:4)

> division
(nada: el programa de C se cerró con el código -1073741795, sin ningún mensaje)
```

El número basura de C puede cambiar: en una prueba anterior, con otro programa, nos dio 183. C lee lo que haya en la memoria junto a la lista.

## 👾 El Boss: el Número que da la Vuelta

Un `int` de C#, Java y C es una caja de 32 bits: el número más grande que cabe es **2,147,483,647**. Súmale 1… y
**da la vuelta** hasta el más chico, como el cuentakilómetros de un coche viejo:

```text
> dotnet run vuelta.cs
Puntos + 1: -2147483648

> python vuelta.py
Puntos + 1: 2147483648

> node vuelta.js
Puntos + 1: 2147483648
Enorme + 2: 9007199254740992
```

Python agranda la caja solita: sus enteros no tienen límite. JavaScript aguanta el 2,147,483,648, pero arriba de
**9,007,199,254,740,991** pierde exactitud: 9,007,199,254,740,991 + 2 le da …992, no …993.

El arreglo: una caja más grande.

| Lenguaje | Arreglo | Resultado |
| --- | --- | --- |
| C# | `long puntos = 2147483647;` | `2147483648` |
| Java | `long puntos = 2147483647;` | `2147483648` |
| C | `long long puntos = 2147483647;` y `%lld` | `2147483648` |
| JavaScript | `9007199254740991n + 2n` (BigInt, con `n`) | `9007199254740993n` |

## Misión resuelta: `"5" + 3`

| Lenguaje | Resultado |
| --- | --- |
| Python | 💥 `TypeError: can only concatenate str (not "int") to str` |
| JavaScript | `53` (y `"5" - 3` da `2`: con `-` sí convierte a número) |
| C# | `53` |
| Java | `53` |
| C | Compila con un `warning` y no imprime nada: en C, `"5" + 3` no es texto más número, es "brincar 3 lugares en la memoria" |

## Errores comunes

| Error | Solución |
| --- | --- |
| El programa de C no imprime nada y se cierra | Puede ser una división entre cero: C no te avisa. Revisa el divisor antes de dividir |
| `-2147483648` donde esperabas un número grande | Se desbordó el `int`: usa `long` (C#, Java) o `long long` (C) |
| `NaN` en JavaScript | Algo que no era número se metió en una cuenta: revisa con `Number.isNaN(x)` |
| `java.lang.NumberFormatException` / `System.FormatException` | El texto no es un número: valídalo antes (en Java con `try/catch`, en C# con `int.TryParse`) |
