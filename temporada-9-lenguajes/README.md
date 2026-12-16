# 🏁 Temporada 9: El mismo programa en 5 lenguajes

El **mismo** programa escrito en **Python, JavaScript, C#, Java y C**, y comparado en tres cosas que se pueden medir:
cuánto cuesta escribirlo, qué tan rápido corre y qué tan robusto es cuando algo sale mal. Spoiler: no hay un
lenguaje ganador. Cada uno gana en algo.

Antes de empezar, instala lo que te falte (todo es gratis):

| Lenguaje | Qué instalar | Para comprobar |
| --- | --- | --- |
| Python | [python.org](https://www.python.org/downloads/) (ya lo tienes desde el Nivel 0) | `python --version` |
| JavaScript | [Node.js](https://nodejs.org) (la versión LTS) | `node --version` |
| C# | [.NET SDK](https://dotnet.microsoft.com/download) 10 o más nuevo | `dotnet --version` |
| Java | Un JDK, por ejemplo [Temurin 25](https://adoptium.net) | `javac -version` |
| C | GCC: en Windows, [WinLibs](https://winlibs.com) (o `winget install BrechtSanders.WinLibs.POSIX.UCRT`) | `gcc --version` |

En Windows también puedes instalar Java con `winget install EclipseAdoptium.Temurin.25.JDK`. Después de instalar,
**abre una terminal nueva** (las que ya estaban abiertas no ven los programas nuevos).

Cómo se corre cada uno (sin proyectos ni editores especiales):

```bash
python hola.py
node hola.js
dotnet run hola.cs
javac Hola.java      # primero compilas…
java Hola            # …luego corres
gcc -O2 hola.c -o hola
hola                 # en Mac/Linux: ./hola
```

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | Hola mundo en 5 lenguajes: compilar contra interpretar, tipos, llaves y punto y coma; con la edad entre comillas, C#, Java y C se quejan al compilar, Python truena al correr y JavaScript dice que 15 + 5 = 155 | [`episodio-1-hola-mundo`](episodio-1-hola-mundo) |
| 2 | La carrera de velocidad: los primos menores que 2,000,000 en los 5, cronometrados por dentro, 5 corridas y la mediana (Python 10.78 s; JavaScript, Java y C 0.25 s; C# 0.34 s); el Boss mide con un reloj de afuera | [`episodio-2-carrera`](episodio-2-carrera) |
| 3 | ¿Qué tan robusto es? `"mil"` donde va un número, `10 / 0`, el sexto de una lista de 3 y `2147483647 + 1` en los 5: Python, C# y Java truenan con un mensaje claro, JavaScript sigue con `NaN`, `Infinity` y `undefined`, y C sigue con basura o se cierra en silencio; el Boss es el número que da la vuelta (`-2147483648`) | [`episodio-3-robustez`](episodio-3-robustez) |
| 4 | ¿Cuál elijo? La tabla final de la temporada en Python (líneas, pasos, carrera y qué pasa si algo sale mal), para qué sirve cada lenguaje y el Boss del Fanático que contesta "Python" para todo; se arregla con un diccionario de proyectos | [`episodio-4-cual-elijo`](episodio-4-cual-elijo) |

Cada carpeta trae el código del video, listo para correr, y la misión resuelta.
