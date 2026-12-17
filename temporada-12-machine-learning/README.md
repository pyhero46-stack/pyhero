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

`ventas_2026.xlsx` (en cada carpeta) son datos de ejemplo: las ventas de cada día de enero a noviembre de 2026 de
las 10 tiendas (3,340 renglones), con una regla escondida que el modelo tiene que descubrir.
