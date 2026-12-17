# Episodio 2: Todas tus facturas en un Excel

| Archivo | Qué hace |
| --- | --- |
| `facturas/` | 120 facturas DE EJEMPLO de enero a noviembre (datos inventados, sin validez fiscal) |
| `juntar.py` | Recorre la carpeta con `glob`, saca 5 datos de cada factura y los guarda en `mis_facturas.xlsx` |
| `boss_factura_gemela.py` | El Boss: ¿por qué 120 facturas tienen solo 119 folios fiscales? |
| `arreglo.py` | El arreglo: `drop_duplicates("UUID")` |
| `mision.py` | Misión resuelta: los gastos de cada mes y su gráfica de barras (`gastos_por_mes.png`). Corre antes `arreglo.py` |

## Cómo se corre

```bash
python juntar.py
```

```text
120 facturas
Gastaste: $368,509.90
```

Cada factura se vuelve un renglón: un diccionario con la fecha, el proveedor, el total, el UUID y el nombre del
archivo, que `append` agrega a una lista. La lista se vuelve un `DataFrame` y el `DataFrame`, un Excel. Ojo: `get`
siempre da texto, por eso el total va con `float(...)`: para poder sumarlo.

## 👾 El Boss: la Factura Gemela

```text
120 facturas, pero 119 folios fiscales distintos
                                     Archivo               Proveedor   Total
    91E0B539-36E5-4725-BB20-E1D5916B2B37.xml PAPELERIA LA HOJA FELIZ 1018.15
91E0B539-36E5-4725-BB20-E1D5916B2B37 (1).xml PAPELERIA LA HOJA FELIZ 1018.15
```

La factura de la papelería se bajó dos veces del portal y Windows le puso `(1)` a la segunda. Mismo proveedor, mismo
total y mismo UUID: es la misma factura, y la estábamos sumando dos veces. Como el UUID (el folio fiscal) nunca se
repite, si se repite… es la misma:

```python
tabla = tabla.drop_duplicates("UUID")
```

```text
119 facturas
Gastaste: $367,491.75
```

## 🎯 La misión (resuelta en `mision.py`)

```text
El mes que más gastaste: 2
```

Febrero: $47,831.13 (ese mes llegó la computadora nueva).

## Errores comunes

| Error | Por qué | Arreglo |
| --- | --- | --- |
| `KeyError: 'Fecha'` al ordenar | La lista quedó vacía: no encontró ningún `.xml` (la carpeta `facturas` no está junto al script, o la terminal está en otra carpeta) | Abre la terminal en la carpeta del episodio y revisa el `glob("*.xml")` |
| `TypeError` al sumar los totales | Se te olvidó el `float(...)`: estás sumando texto | `float(raiz.get("Total"))` |
| `PermissionError` al guardar el Excel | Tienes `mis_facturas.xlsx` abierto en Excel | Ciérralo y vuelve a correr |

Lo que sale arriba es lo que imprimieron los scripts de verdad con Python 3.14 y pandas 3.0. Las facturas son de
ejemplo.
