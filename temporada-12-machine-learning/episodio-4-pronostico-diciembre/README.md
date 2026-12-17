# Episodio 4: El pronóstico de diciembre (Boss final)

| Archivo | Qué hace |
| --- | --- |
| `ventas_2026.xlsx` | Las mismas ventas de cada día de los episodios anteriores |
| `bosque.py` | Las 10 tiendas a la vez (`get_dummies`) y el bosque aleatorio contra la recta |
| `boss_espia_del_futuro.py` | El Boss final: un modelo que usa los clientes… un dato que todavía no existe |
| `pronostico.py` | El pronóstico de diciembre por tienda, su gráfica (`pronostico_diciembre.png`) y el modelo guardado (`modelo_ventas.joblib`) |
| `mision.py` | Misión resuelta: la opción "Pronóstico" del Centro de Mando con `joblib.load` |

## Cómo se corre

```bash
python bosque.py
```

```text
12 columnas: Tienda_Tienda PyHero Cancún …
la recta   calificación en el examen: 0.87
el bosque  calificación en el examen: 0.89
```

El modelo solo entiende números, y la tienda es texto. `pd.get_dummies` convierte cada tienda en su propia columna:
1 si es esa tienda y 0 si no. (Por eso las columnas se llaman `Tienda_` + el nombre.) El **bosque aleatorio**
(`RandomForestRegressor`) son 100 árboles de decisión que al final votan: gana por poquito.

## 👾 El Boss final: el Espía del Futuro

`boss_espia_del_futuro.py` le da al bosque también la columna `Clientes`:

```text
Calificación en el examen: 0.96
Traceback (most recent call last):
  …
ValueError: The feature names should match those that were passed during fit.
Feature names seen at fit time, yet now missing:
- Clientes
```

¡0.96! Pero para pronosticar el primer sábado de diciembre necesita saber cuántos clientes van a llegar… y eso se
sabe hasta que el día ya pasó. En el examen se ve increíble, y en la vida real no se puede usar (a esto se le llama
*fuga de datos* o *data leakage*). **La regla: usa solo lo que vas a saber antes.** El fin de semana y la promoción
sí los sabes; los clientes, no. Por eso nos quedamos con el bosque honesto: 0.89.

## El pronóstico

```bash
python pronostico.py
```

```text
310 días por predecir
León         $     173,623
Mérida       $     220,192
Tijuana      $     269,571
Querétaro    $     332,521
Puebla       $     370,156
Cancún       $     436,661
Guadalajara  $     618,978
Monterrey    $     707,970
Polanco      $     811,024
Centro       $     980,304
TOTAL        $   4,920,999
Modelo guardado en modelo_ventas.joblib
```

El bosque aprende con **todos** los días (ya lo calificamos). Luego armamos la tabla del futuro: los 31 días de
diciembre (`pd.date_range`) por las 10 tiendas (`merge(how="cross")`), con promoción todos los sábados. Al final,
`joblib.dump` guarda el modelo ya entrenado para usarlo después sin entrenarlo otra vez.

## 🎯 La misión (resuelta en `mision.py`)

Primero corre `pronostico.py` (crea `modelo_ventas.joblib`), y luego:

```text
=== CENTRO DE MANDO PYHERO · PRONÓSTICO ===
Tienda (Centro, Polanco, Mérida…): Centro
Fecha (AAAA-MM-DD): 2026-12-19
¿Hay promoción? (s/n): s
Pronóstico para Tienda PyHero Centro el 19/12/2026: $45,797
```

`reindex(columns=columnas, fill_value=False)` acomoda las columnas igualito a como el modelo las aprendió
(`bosque.feature_names_in_`).

## Errores comunes

| Error | Por qué | Arreglo |
| --- | --- | --- |
| `ValueError: … Feature names seen at fit time, yet now missing` | Le falta una columna que usó al aprender | Usa solo columnas que vas a tener antes, y las mismas al predecir |
| `ValueError: … Feature names unseen at fit time` | Una tienda nueva (o mal escrita) creó una columna que el modelo no conoce | Revisa el nombre: `mision.py` avisa "No conozco esa tienda" antes de predecir |
| `FileNotFoundError: … modelo_ventas.joblib` | Corriste `mision.py` antes que `pronostico.py` | Corre primero `pronostico.py` |
| La gráfica dice `1e6` abajo | Las cantidades están en millones | Así se lee: `1.0` en el eje = $1,000,000 |

Los números de arriba salieron de correr los scripts de verdad con Python 3.14 y scikit-learn 1.10. Los datos son de
ejemplo: con tus datos, la receta es la misma.
