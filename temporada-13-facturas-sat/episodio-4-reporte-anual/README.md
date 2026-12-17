# Episodio 4: El reporte del año (Boss final)

| Archivo | Qué hace |
| --- | --- |
| `facturas/` | Las 131 facturas DE EJEMPLO del año, ya con diciembre (datos inventados, sin validez fiscal). Una viene cortada a la mitad, a propósito |
| `boss_xml_roto.py` | El Boss final: abre todas… y truena |
| `reporte_anual.py` | El reporte: `try`/`except` para los XML rotos, y `reporte_2026.xlsx` con tres hojas más la gráfica `gastos_2026.png` |
| `mision.py` | Misión resuelta: la opción "Buscar facturas" del Centro de Mando. Corre antes `reporte_anual.py` |

## 👾 El Boss final: el XML Roto

```bash
python boss_xml_roto.py
```

```text
131 archivos, ya con diciembre
Traceback (most recent call last):
  File "C:\PyHero\episodio-4-reporte-anual\boss_xml_roto.py", line 9, in <module>
    raiz = ET.parse(archivo).getroot()
  (…)
xml.etree.ElementTree.ParseError: unclosed token: line 7, column 4
```

Una factura de la gasolinera se cortó a la mitad (la descarga se interrumpió). Por un solo archivo roto el programa
entero se cae: leyó 42 facturas y las otras 88 ni las tocó. El arreglo: `try`/`except`, anotar el archivo roto y
seguir con `continue`:

```python
try:
    raiz = ET.parse(archivo).getroot()
except ET.ParseError as error:  # un XML que no se puede leer
    rotos.append(archivo.name)
    print("No pude leer", archivo.name, "-", error)
    continue
```

## Tu reporte del año

```bash
python reporte_anual.py
```

```text
No pude leer 5F649A87-F9C6-4003-9B43-E030ACF6077E.xml - unclosed token: line 7, column 4
129 facturas leídas, 1 para revisar
Gastos del año: $407,777.88  (IVA: $55,590.16)
Reporte guardado en reporte_2026.xlsx
```

`pd.ExcelWriter` mete varias tablas en un solo Excel: cada `to_excel(excel, sheet_name=...)` va a su propia hoja
(Facturas, Por mes y Por proveedor). El mes que más se gastó fue febrero: $48,700.06.

## 🎯 La misión final (resuelta en `mision.py`)

```text
=== CENTRO DE MANDO PYHERO · BUSCAR FACTURAS ===
¿Qué proveedor buscas? gasolinera
2026-11-04  GASOLINERA EL BUEN CAMINO  $    785.75
2026-11-04  GASOLINERA EL BUEN CAMINO  $  1,128.69
2026-11-21  GASOLINERA EL BUEN CAMINO  $  1,507.23
2026-12-01  GASOLINERA EL BUEN CAMINO  $  1,497.49
2026-12-15  GASOLINERA EL BUEN CAMINO  $    709.41
37 facturas, en total $41,745.86
```

```text
¿Qué proveedor buscas? zapatos
No encontré facturas de ZAPATOS
```

## Errores comunes

| Error | Por qué | Arreglo |
| --- | --- | --- |
| `xml.etree.ElementTree.ParseError: unclosed token` (o `no element found`) | Un XML cortado o vacío | `try`/`except ET.ParseError` y vuelve a bajar esa factura del portal |
| `FileNotFoundError: … 'reporte_2026.xlsx'` en la misión | No has corrido `reporte_anual.py` | Córrelo primero |
| `PermissionError` al guardar | Tienes `reporte_2026.xlsx` abierto en Excel | Ciérralo y vuelve a correr |
| "No encontré facturas de GASOLINA" | `contains` busca el texto tal cual: "GASOLINA" no está dentro de "GASOLINERA EL BUEN CAMINO" | Busca una parte que sí venga en el nombre ("gasolinera", "buen camino") |

Lo que sale arriba es lo que imprimieron los scripts de verdad con Python 3.14 y pandas 3.0. Las facturas son de
ejemplo, y esto no es asesoría fiscal: para tu declaración, pregúntale a tu contador.
