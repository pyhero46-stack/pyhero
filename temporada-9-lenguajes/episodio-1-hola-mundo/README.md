# Episodio 1: Hola mundo en 5 lenguajes

| Archivo | Qué hace |
| --- | --- |
| `hola.py`, `hola.js`, `hola.cs`, `Hola.java`, `hola.c` | El mismo programa en los 5 lenguajes: un nombre, una edad y una suma |
| `boss.py`, `boss.js`, `boss.cs`, `Boss.java`, `boss.c` | El Boss: la edad entre comillas (texto en vez de número) |
| `arreglo.py`, `arreglo.js` | El arreglo: convertir el texto en número con `int()` y `Number()` |
| `mision.py`, `Mision.java` | Misión resuelta: tu nombre y tu edad en 2 lenguajes |

## Compilar contra interpretar

Tu computadora solo entiende ceros y unos: alguien tiene que traducir tu programa.

- Un **intérprete** traduce línea por línea mientras el programa corre: **Python** y **JavaScript**.
- Un **compilador** traduce todo el programa antes de correrlo: **C**. Si encuentra un error, no corre nada.
- **C#** y **Java** hacen las dos cosas: compilan primero y terminan de traducir mientras corre.

| Lenguaje | Líneas | Pasos para correrlo |
| --- | --- | --- |
| Python | 4 | `python hola.py` |
| JavaScript | 4 | `node hola.js` |
| C# | 4 | `dotnet run hola.cs` |
| Java | 8 | `javac Hola.java` y `java Hola` |
| C | 9 | `gcc -O2 hola.c -o hola` y `hola` |

Los cinco imprimen lo mismo:

```text
Hola, PyHero!
La suma: 15 + 5 = 20
```

¿Por qué sin acentos? En la terminal de Windows, C imprime letras raras con la ñ y los acentos. Si te pasa, escribe
`chcp 65001` antes de correrlo.

## 👾 El Boss: el Compilador Gruñón

Ponemos la edad entre comillas: `edad = "15"`. Ahora es texto, no número. Esto es lo que pasa de verdad:

```text
> dotnet run boss.cs
boss.cs(2,12): error CS0029: No se puede convertir implícitamente el tipo 'string' en 'int'

> javac Boss.java
Boss.java:4: error: incompatible types: String cannot be converted to int

> gcc -O2 boss.c -o boss
boss.c:5:16: error: initialization of 'int' from 'char *' makes integer from pointer without a cast [-Wint-conversion]
```

C#, Java y C ni siquiera lo corren: el compilador se queja **antes** y te dice la línea y qué está mal.

```text
> python boss.py
Hola, PyHero!
Traceback (most recent call last):
  File "boss.py", line 4, in <module>
    print(f"La suma: {edad} + 5 = {edad + 5}")
TypeError: can only concatenate str (not "int") to str

> node boss.js
Hola, PyHero!
La suma: 15 + 5 = 155
```

Python lo corre y truena en la línea 4. JavaScript **no truena**: pega el 5 al texto y te dice que 15 + 5 = 155.

El compilador gruñón no es tu enemigo: te avisa antes de que el error le llegue a tu usuario.

El arreglo: convertir el texto en número.

```python
edad = int("15")  # int() convierte el texto en número
```

```javascript
const edad = Number("15"); // Number() convierte el texto en número
```

## Errores comunes

| Error | Solución |
| --- | --- |
| `"python" no se reconoce…` / `"javac" no se reconoce…` / `"gcc" no se reconoce…` | No está instalado, o la terminal se abrió antes de instalarlo: abre una terminal nueva |
| `error: class Hola is public, should be declared in a file named Hola.java` | En Java, el archivo se llama EXACTAMENTE como la clase, con mayúscula |
| `Error: no se ha encontrado o cargado la clase principal Hola` | Primero compila con `javac Hola.java` (o córrelo directo con `java Hola.java`) |
| `error: expected ',' or ';' before 'printf'` (C) o `error CS1003: Error de sintaxis, se esperaba ','` (C#) | Te faltó el punto y coma al final de la línea de ARRIBA (el error sale en la siguiente) |
| Letras raras en lugar de acentos | Escribe `chcp 65001` en la terminal antes de correrlo |
| `dotnet run hola.cs` no funciona | Necesitas .NET 10 o más nuevo: `dotnet --version` |
