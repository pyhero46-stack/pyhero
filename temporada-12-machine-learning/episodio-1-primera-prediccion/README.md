# Episodio 1: Tu primera predicción

| Archivo | Qué hace |
| --- | --- |
| `ventas_2026.xlsx` | Las ventas de cada día, de enero a noviembre de 2026, de las 10 Tiendas PyHero (3,340 renglones) |
| `puntos.py` | Cada día de la Tienda PyHero Centro como un puntito: sus clientes contra sus ventas (`puntos.png`) |
| `prediccion.py` | Tu primer modelo: `LinearRegression`, `fit` para aprender y `predict` para predecir (`recta.png`) |
| `boss_dimension_perdida.py` | El Boss: lo mismo, pero con un solo corchete… y truena |
| `mision.py` | Misión resuelta: predecir con dos columnas, clientes y promoción |

## Cómo se corre

```bash
pip install scikit-learn
python prediccion.py
```

```text
Cada cliente deja $735
Con 30 clientes vas a vender $20,382
Con 45 clientes vas a vender $31,400
Con 60 clientes vas a vender $42,419
```

La idea de machine learning: tú no le escribes la regla a Python. Le das muchos ejemplos (334 días de Centro) y él
descubre la regla solito. En scikit-learn siempre es igual:

```python
modelo = LinearRegression()
modelo.fit(X, y)           # aprende: X es lo que ya sabes, y lo que quieres predecir
modelo.predict(nuevos)     # predice para datos que nunca vio
```

## 👾 El Boss: la Dimensión Perdida

`boss_dimension_perdida.py` usa un solo corchete:

```python
X = centro["Clientes"]    # un solo corchete
```

```text
Traceback (most recent call last):
  File "...\boss_dimension_perdida.py", line 13, in <module>
    modelo.fit(X, y)
...
ValueError: Expected a 2-dimensional container but got <class 'pandas.Series'> instead. Pass a DataFrame containing a single row (i.e. single sample) or a single column (i.e. single feature) instead.
```

Con un corchete, pandas te da una sola columna suelta (una `Series`, de 1 dimensión, como una lista). Con dos
corchetes te da una **tabla** (un `DataFrame`, de 2 dimensiones: renglones y columnas), aunque tenga una sola
columna. scikit-learn siempre quiere una tabla en la `X`, porque casi siempre vas a usar varias columnas.

```python
X = centro[["Clientes"]]  # doble corchete: una tabla
```

## 🎯 La misión (resuelta en `mision.py`)

Predecir con dos columnas: los clientes y si hubo promoción.

```text
Clientes +790
Promo    -3,742
60 clientes, sin promoción: $43,699
60 clientes, con promoción: $39,958
```

¡Sorpresa! Con los mismos clientes, un día con promoción vende **menos**: hay descuento, y cada cliente gasta un poco
menos. La promoción sirve porque trae **más gente**, no porque cada uno gaste más.

## Errores comunes

| Error | Por qué | Arreglo |
| --- | --- | --- |
| `ModuleNotFoundError: No module named 'sklearn'` | No has instalado scikit-learn (se instala como `scikit-learn`, se importa como `sklearn`) | `pip install scikit-learn` |
| `ValueError: Expected a 2-dimensional container…` | La `X` tiene un solo corchete | `centro[["Clientes"]]` |
| `FileNotFoundError: … ventas_2026.xlsx` | Corriste el script desde otra carpeta | Abre la terminal en esta carpeta (o usa `Path(__file__).parent`, como en la T11) |
| La gráfica no aparece | Falta `plt.show()` o la ventana quedó atrás | Busca la ventana de matplotlib; la imagen también queda guardada como `.png` |

Los datos son de ejemplo (`herramientas/datos_t12.py` del curso, con semilla fija): siguen una regla escondida
(más clientes, fines de semana y promociones) con un poco de azar. Todo lo de arriba salió de correr los scripts de
verdad con Python 3.14 y scikit-learn 1.10.
