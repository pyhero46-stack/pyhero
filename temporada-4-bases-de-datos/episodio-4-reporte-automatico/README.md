# Episodio 4: Boss final, el Reporte Automático

Cada lunes, el mismo reporte: ventas por ciudad, en Excel y con su gráfica. Aquí lo automatizas: Pandas, SQLite y
Matplotlib juntos en un solo script.

| Archivo | Qué hace |
| --- | --- |
| `sucursales.xlsx` | Las 10 Tiendas PyHero de la Temporada 3 (Episodio 4): nombre, ciudad, lat, lon, ventas y clientes |
| `excel_a_base.py` | Del Excel a la base: `to_sql` guarda el DataFrame entero como la tabla `sucursales` de `pyhero.db` |
| `ventas_por_ciudad.py` | La pregunta: `GROUP BY ciudad` con `SUM(ventas)`, y `read_sql` te la regresa como DataFrame |
| `reporte_automatico.py` | Boss final: los tres pasos juntos. Deja `reporte.xlsx` y `reporte.png` |
| `mision.py` | Misión resuelta: el reporte también trae los clientes de cada ciudad (`reporte_clientes.xlsx`) |

Necesitas `pandas`, `openpyxl` y `matplotlib` (los mismos de las Temporadas 2 y 3):

```text
pip install pandas openpyxl matplotlib
```

Córrelos desde esta carpeta:

```text
> python excel_a_base.py
10 sucursales en la base
> python ventas_por_ciudad.py
             ciudad    total
0  Ciudad de México  1510000
1         Monterrey   610000
2       Guadalajara   540000
...
8              León   150000
> python reporte_automatico.py
¡Reporte listo! reporte.xlsx y reporte.png
```

## Pandas + SQL

```python
df.to_sql("sucursales", conexion, if_exists="replace", index=False)   # DataFrame → tabla
reporte = pd.read_sql(consulta, conexion)                             # consulta → DataFrame
```

- `to_sql` crea la tabla y mete todas las filas: sin `CREATE TABLE` y sin un solo `INSERT`.
- `if_exists="replace"`: si la tabla ya existe, la reemplaza (así puedes correrlo cada lunes).
  Con `"append"` le agrega las filas al final.
- `index=False`: no guarda el índice de Pandas (0, 1, 2…) como otra columna.
- `read_sql` hace la consulta y te regresa un DataFrame, listo para `to_excel` o para una gráfica.

## GROUP BY: juntar y sumar

```sql
SELECT ciudad, SUM(ventas) AS total
FROM sucursales
GROUP BY ciudad
ORDER BY total DESC
```

`GROUP BY ciudad` junta las filas que tienen la misma ciudad, y `SUM(ventas)` suma sus ventas. Ciudad de México
tiene dos tiendas (Centro, 820000, y Polanco, 690000): por eso sale una sola fila con 1510000, y el reporte tiene
9 ciudades aunque haya 10 tiendas. `AS total` le pone nombre a la columna nueva.

La consulta va entre tres comillas (`"""`) para escribirla en varios renglones.

## Errores comunes

| Error | Solución |
| --- | --- |
| `ModuleNotFoundError: No module named 'pandas'` (o `'matplotlib'`) | Instálalo: `pip install pandas openpyxl matplotlib` |
| `ImportError: Missing optional dependency 'openpyxl'` | Pandas necesita `openpyxl` para leer y escribir Excel: `pip install openpyxl` |
| `FileNotFoundError: ... 'sucursales.xlsx'` | Córrelo desde esta carpeta, donde está el Excel |
| `ValueError: Table 'sucursales' already exists.` | Te faltó `if_exists="replace"` en el `to_sql` |
| `pandas.errors.DatabaseError: ... no such table: sucursales` | Todavía no hay tabla: corre primero `excel_a_base.py` |
| `PermissionError: ... 'reporte.xlsx'` | Tienes el reporte abierto en Excel: ciérralo y vuelve a correrlo |
| El eje de la gráfica dice `1e6` | Matplotlib abrevia los números grandes: `plt.ticklabel_format(axis="y", style="plain")` los pone completos |
| En el Excel sale una columna extra con 0, 1, 2… | Te faltó `index=False` en el `to_excel` (o en el `to_sql`) |
