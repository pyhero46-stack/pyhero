# 🔮 Temporada 12: Machine learning básico

El jefe de las Tiendas PyHero ya tiene sus reportes solitos (Temporada 11)… y ahora pregunta: **"¿cuánto vamos a
vender en diciembre?"**. En esta temporada, Python aprende de las ventas de enero a noviembre y **predice**.

Antes de empezar:

```bash
pip install scikit-learn
```

(pandas, openpyxl y matplotlib ya los tienes desde el [Nivel 5](../nivel-5-pandas-excel) y la
[Temporada 2](../temporada-2-graficas).)

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | Tu primera predicción: la gráfica de puntos, `LinearRegression`, `fit` para aprender y `predict` para predecir ("cada cliente deja $735"); el Boss es la Dimensión Perdida (con un solo corchete la `X` no es una tabla y `fit` truena con `ValueError`), que se arregla con doble corchete | [`episodio-1-primera-prediccion`](episodio-1-primera-prediccion) |
| 2 | ¿Qué tan bueno es tu modelo?: `train_test_split` (días para aprender y para el examen), `score` y `mean_absolute_error`, y el árbol de decisión; el Boss es el Modelo Tramposo (un árbol sin límite saca 0.99 con lo que ya vio y 0.65 en el examen: sobreajuste), que se arregla con `max_depth` y calificando siempre con datos nuevos | [`episodio-2-que-tan-bueno`](episodio-2-que-tan-bueno) |
| 3 | ¿Será día récord?: clasificar (sí o no) con `LogisticRegression`, `predict_proba` y `stratify`; el Boss es el Modelo Flojo (95% de aciertos, pero de 43 días récord atrapó 0), que se descubre con la matriz de confusión y se arregla con `class_weight="balanced"` | [`episodio-3-dia-record`](episodio-3-dia-record) |
| 4 | El pronóstico de diciembre (Boss final): `get_dummies` para las 10 tiendas, `RandomForestRegressor` contra la recta, la tabla del futuro con `date_range` y `merge(how="cross")`, y `joblib.dump`/`joblib.load`; el Boss es el Espía del Futuro (con los clientes saca 0.96… pero ese dato no existe antes del día) | [`episodio-4-pronostico-diciembre`](episodio-4-pronostico-diciembre) |

`ventas_2026.xlsx` (en cada carpeta) son datos de ejemplo: las ventas de cada día de enero a noviembre de 2026 de
las 10 tiendas (3,340 renglones), con una regla escondida que el modelo tiene que descubrir.
