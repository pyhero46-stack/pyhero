# Episodio 2: ¿Qué tan bueno es tu modelo?

| Archivo | Qué hace |
| --- | --- |
| `ventas_2026.xlsx` | Las mismas ventas de cada día del Episodio 1 |
| `examen.py` | Separa los días en dos (`train_test_split`): unos para aprender y otros para el examen; califica con `score` y `mean_absolute_error` |
| `arbol.py` | Un árbol de decisión de 2 niveles y sus preguntas (`export_text`) |
| `boss_modelo_tramposo.py` | El Boss: un árbol sin límite que saca casi 10 en la práctica… y reprueba el examen |
| `arbol_limitado.py` | El arreglo: el árbol con `max_depth=4` contra la recta |
| `mision.py` | Misión resuelta: `max_depth` del 1 al 10 y la gráfica de las dos calificaciones (`profundidades.png`) |

## Cómo se corre

```bash
python examen.py
```

```text
250 días para aprender y 84 para el examen
Calificación en el examen: 0.84
Se equivoca por $2,384 en promedio
```

`train_test_split` escoge al azar el 25% de los días para el examen (con `random_state=0`, siempre los mismos). El
modelo **nunca** ve esos días mientras aprende. `score` es la calificación: 1 es perfecto y 0 no sirve.
`mean_absolute_error` te dice el error en pesos.

```bash
python arbol.py
```

```text
|--- Clientes <= 48.50
|   |--- Clientes <= 39.50
|   |   |--- value: [23756.32]
|   |--- Clientes >  39.50
|   |   |--- value: [30402.94]
|--- Clientes >  48.50
|   |--- Clientes <= 55.50
|   |   |--- value: [35818.03]
|   |--- Clientes >  55.50
|   |   |--- value: [44286.00]
```

El árbol de decisión juega a las adivinanzas: hace preguntas de sí o no, y al final de cada camino da su predicción.

## 👾 El Boss: el Modelo Tramposo

`boss_modelo_tramposo.py` usa un árbol **sin límite** de preguntas y una columna más (el día del mes):

```text
Calificación con los mismos días: 0.99
Con los días que ya vio:  0.99
Con días nuevos (examen): 0.65
```

¡Casi perfecto… con los días con los que aprendió! Con días nuevos se desploma: no aprendió la regla, se aprendió
las respuestas de memoria. A eso se le llama **sobreajuste** (*overfitting*).

El arreglo, en `arbol_limitado.py`: limitar las preguntas con `max_depth`… y comparar con la recta:

```text
modelo              aprende   examen
árbol sin límite       0.99     0.65
árbol max_depth=4      0.87     0.80
la recta               0.86     0.84
```

¡A veces lo simple gana! **Regla de oro:** califica siempre con datos que el modelo no vio.

## 🎯 La misión (resuelta en `mision.py`)

```text
max_depth= 1  aprende 0.53  examen 0.43
max_depth= 2  aprende 0.76  examen 0.65
max_depth= 3  aprende 0.83  examen 0.78
max_depth= 4  aprende 0.87  examen 0.80
max_depth= 5  aprende 0.89  examen 0.78
max_depth= 6  aprende 0.91  examen 0.76
max_depth= 7  aprende 0.93  examen 0.76
max_depth= 8  aprende 0.95  examen 0.70
max_depth= 9  aprende 0.97  examen 0.69
max_depth=10  aprende 0.97  examen 0.69
La mejor calificación en el examen: max_depth = 4
```

Mientras más preguntas, mejor le va en lo que ya vio… pero después de 4, peor en el examen.

## Errores comunes

| Error | Por qué | Arreglo |
| --- | --- | --- |
| La calificación cambia cada vez que lo corres | `train_test_split` escoge días distintos cada vez | Ponle `random_state=0` (o cualquier número fijo) |
| `ValueError: too many values to unpack` | Faltan variables: `train_test_split` regresa **4** cosas | `X_aprende, X_examen, y_aprende, y_examen = …` |
| `AttributeError: Can only use .dt accessor with datetimelike values` | La columna Fecha no se leyó como fecha | `pd.to_datetime(datos["Fecha"]).dt.day` |
| Tu modelo saca 1.00 | Lo estás calificando con los mismos datos con los que aprendió | Califica con `X_examen` y `y_examen` |

Los números de arriba salieron de correr los scripts de verdad con Python 3.14 y scikit-learn 1.10. Los datos son de
ejemplo.
