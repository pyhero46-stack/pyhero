# Episodio 3: ¿Será día récord? Clasificar

| Archivo | Qué hace |
| --- | --- |
| `ventas_2026.xlsx` | Las mismas ventas de cada día de los episodios anteriores |
| `records.py` | Marca los días récord (el 5% más alto de cada tienda) y cuenta cuándo pasan |
| `clasificar.py` | `LogisticRegression`: ¿un sábado con promoción será récord? (`predict` y `predict_proba`) |
| `boss_modelo_flojo.py` | El Boss: 95% de aciertos… y la matriz de confusión dice que no atrapó ni un récord |
| `arreglo.py` | El arreglo: `class_weight="balanced"` |
| `mision.py` | Misión resuelta: la probabilidad de récord de los cuatro tipos de día |

## Cómo se corre

```bash
python records.py
```

```text
174 días récord de 3340
FinDeSemana  Promo
0            0        0.00
             1        0.01
1            0        0.15
             1        0.46
Name: Record, dtype: float64
```

Un día récord es de los mejores días de **su** tienda: `groupby("Tienda")` + `transform("quantile", 0.95)` saca el
tope de cada una. Entre semana casi nunca hay récord; en fin de semana con promoción, casi la mitad de las veces.

```bash
python clasificar.py
```

```text
Aciertos en el examen: 95%
¿Un sábado con promoción será récord? 0
Probabilidad: 42%
```

Cuando la respuesta es sí o no, se llama **clasificar**. `predict` da la respuesta (1 o 0) y `predict_proba` la
probabilidad. Como 42% no llega a la mitad, la respuesta es 0 (no). `stratify=y` hace que el examen tenga récords en
la misma proporción que todos los datos.

## 👾 El Boss: el Modelo Flojo

```text
Aciertos en el examen: 95%
[[792   0]
 [ 43   0]]
Días récord en el examen: 43, y el modelo atrapó: 0
```

La **matriz de confusión**: los renglones son lo que pasó de verdad (normal, récord) y las columnas lo que dijo el
modelo (no, sí). Acertó los 792 días normales… y de 43 días récord no atrapó ni uno. Siempre dice que no: como los
récords son poquitos, eso ya da 95%. Es una alarma de incendios que nunca suena.

El arreglo, en `arreglo.py`: `LogisticRegression(class_weight="balanced")` (los récords son pocos: que cuenten más).

```text
Aciertos en el examen: 74%
[[577 215]
 [  0  43]]
Días récord en el examen: 43, y el modelo atrapó: 43
```

Baja a 74% y da 215 falsas alarmas… pero no se le escapa ni un récord. **No te fíes del porcentaje: mira la
matriz.**

## 🎯 La misión (resuelta en `mision.py`)

```text
entre semana, sin promo      0%
entre semana, con promo      1%
fin de semana, sin promo    14%
fin de semana, con promo    44%
```

(La misión entrena con todos los días, por eso el sábado con promo da 44% y no 42%.)

## Errores comunes

| Error | Por qué | Arreglo |
| --- | --- | --- |
| `ValueError: This solver needs samples of at least 2 classes` | Tu columna `Record` quedó toda en 0 (o toda en 1): el modelo no tiene de dónde aprender | Revisa con `datos["Record"].sum()` que sí haya récords |
| `predict` siempre da 0 | Los récords son pocos y al modelo le conviene decir siempre que no | `class_weight="balanced"`, y mira la matriz de confusión |
| `predict_proba` regresa dos números | Uno por clase: `[prob. de 0, prob. de 1]` | Usa `[0][1]` para la probabilidad de récord |
| `ValueError: The feature names should match` | El DataFrame nuevo tiene otras columnas | Usa los mismos nombres: `FinDeSemana` y `Promo` |

Los números de arriba salieron de correr los scripts de verdad con Python 3.14 y scikit-learn 1.10. Los datos son de
ejemplo.
