# Episodio 2: Junta 10 Excel en uno

| Archivo | Qué hace |
| --- | --- |
| `ordenados/` | Los 10 Excel de noviembre, ya con buen nombre (los que dejó `ordenar.py` del Episodio 1) |
| `juntar.py` | Lee los 10, los pega en una sola tabla (`pd.concat`), hace el resumen por tienda y guarda `reporte/consolidado.xlsx` con formato |
| `boss_excel_que_se_come.py` | El Boss: lo mismo, pero guarda el consolidado en la MISMA carpeta de los 10 Excel |
| `mision.py` | Misión resuelta: el resumen y una hoja por cada ciudad (`reporte/por_ciudad.xlsx`) |

## Cómo se corre

```bash
python juntar.py
```

```text
2026-11_cancun.xlsx        30 renglones
2026-11_centro.xlsx        30 renglones
2026-11_guadalajara.xlsx   30 renglones
2026-11_leon.xlsx          30 renglones
2026-11_merida.xlsx        30 renglones
2026-11_monterrey.xlsx     30 renglones
2026-11_polanco.xlsx       30 renglones
2026-11_puebla.xlsx        30 renglones
2026-11_queretaro.xlsx     30 renglones
2026-11_tijuana.xlsx       30 renglones
300 renglones en total
                           Ventas  Clientes
Tienda                                     
Tienda PyHero Centro       820000      1200
Tienda PyHero Polanco      690000       900
Tienda PyHero Monterrey    610000      2200
Tienda PyHero Guadalajara  540000      2600
Tienda PyHero Cancún       370000      4800
Tienda PyHero Puebla       310000      1000
Tienda PyHero Querétaro    280000      1500
Tienda PyHero Tijuana      230000      4300
Tienda PyHero Mérida       190000      3900
Tienda PyHero León         150000      1300
Total: $4,190,000
```

En `reporte/consolidado.xlsx` quedan dos hojas: **Resumen** (con la columna A más ancha y las ventas en pesos,
`$#,##0`) y **Todos los días** (los 300 renglones).

Fíjate en `engine="openpyxl"`: el formato (`column_dimensions`, `number_format`) es de openpyxl. Si en tu
compu también está instalado xlsxwriter, pandas puede escoger ese, y truena (ve la tabla de errores).

## 👾 El Boss: el Excel que se Come a Sí Mismo

`boss_excel_que_se_come.py` guarda `consolidado.xlsx` dentro de `ordenados/`. Lo corrimos tres veces seguidas:

```text
Total: $4,190,000      ← la primera vez, perfecto
...
consolidado.xlsx           10 renglones
310 renglones en total
Total: $8,380,000      ← la segunda
...
consolidado.xlsx           10 renglones
310 renglones en total
Total: $12,570,000     ← la tercera
```

Desde la segunda vez, el `glob("*.xlsx")` también encuentra `consolidado.xlsx` (¡es un Excel de esa carpeta!), lo
lee como si fuera una tienda más y vuelve a sumar todo. Cada corrida, el total crece.

El arreglo, en `juntar.py`: el reporte va en **otra** carpeta.

```python
salida = Path("reporte")
salida.mkdir(exist_ok=True)
...
with pd.ExcelWriter(salida / "consolidado.xlsx", engine="openpyxl") as excel:
```

Corrido dos veces seguidas: `Total: $4,190,000` y `Total: $4,190,000`.

⚠️ Si ya corriste el Boss, borra `ordenados/consolidado.xlsx` antes de seguir (o vuelve a bajar la carpeta).

## Errores reales que te puedes encontrar

| Lo que ves | Por qué | El arreglo |
| --- | --- | --- |
| `ValueError: No objects to concatenate` | Lo corriste desde otra carpeta: `glob` no encontró ningún Excel y `pd.concat` recibió una lista vacía (además, se crea una carpeta `reporte/` donde estabas) | Entra a la carpeta del episodio antes de correrlo |
| `PermissionError: [Errno 13] Permission denied: 'reporte\\consolidado.xlsx'` | Tienes `consolidado.xlsx` abierto en Excel, y Excel no deja que nadie más lo escriba | Cierra el Excel y vuelve a correrlo |
| `AttributeError: 'Worksheet' object has no attribute 'column_dimensions'` | Sin `engine="openpyxl"`, pandas usó xlsxwriter (si lo tienes instalado), que no tiene `column_dimensions` | Pon `engine="openpyxl"` en el `ExcelWriter` |

## Misión resuelta

`mision.py` agrega una hoja por cada ciudad con `groupby("Ciudad")` en un `for`:

```text
Hoja Cancún: 30 renglones, $370,000
Hoja Ciudad de México: 60 renglones, $1,510,000
Hoja Guadalajara: 30 renglones, $540,000
Hoja León: 30 renglones, $150,000
Hoja Monterrey: 30 renglones, $610,000
Hoja Mérida: 30 renglones, $190,000
Hoja Puebla: 30 renglones, $310,000
Hoja Querétaro: 30 renglones, $280,000
Hoja Tijuana: 30 renglones, $230,000
```

Ciudad de México trae 60 renglones: ahí están Centro y Polanco juntas.
