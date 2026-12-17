# 🧾 Temporada 13: Facturas del SAT

Llegan las facturas de los gastos de las Tiendas PyHero: los XML que se bajan del portal del SAT. El jefe pregunta:
**"¿cuánto gastamos este año? ¿cuánto IVA pagamos?"**. En esta temporada, Python abre los XML, los junta en un
Excel y saca las cuentas.

No hay que instalar nada nuevo: `xml.etree.ElementTree` viene con Python, y pandas, openpyxl y matplotlib ya los
tienes desde el [Nivel 5](../nivel-5-pandas-excel) y la [Temporada 2](../temporada-2-graficas).

> ⚠️ Las facturas de estas carpetas son **DE EJEMPLO**: tienen la forma de un CFDI 4.0, pero los RFC, nombres, UUID y
> sellos son inventados y **no tienen validez fiscal** (cada XML lo dice en un comentario). Con tus facturas de
> verdad, el código es el mismo.

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | Abre tu primera factura: qué es un XML, `ET.parse`, `getroot` y `get`, y las partes de un CFDI (Emisor, Receptor, Conceptos, Impuestos y el Timbre con el UUID); el Boss es el Namespace Invisible (`find("Emisor")` da `None` y truena con `AttributeError`), que se arregla con el diccionario `ns` | [`episodio-1-primera-factura`](episodio-1-primera-factura) |
| 2 | Todas tus facturas en un Excel: `Path.glob`, un diccionario por factura, `float` para sumar y `to_excel`; el Boss es la Factura Gemela (120 facturas pero 119 UUID: la misma factura bajada dos veces, "(1).xml"), que se arregla con `drop_duplicates("UUID")` | [`episodio-2-facturas-a-excel`](episodio-2-facturas-a-excel) |
| 3 | ¿Cuánto IVA pagaste?: subtotal + IVA = total, `TotalImpuestosTrasladados` y el IVA de cada proveedor con `groupby`; el Boss es el Dólar Disfrazado (facturas en dólares sumadas como pesos: "un año de servidores: $574.20"), que se arregla con el `TipoCambio` y `get("TipoCambio", "1")` | [`episodio-3-cuanto-iva`](episodio-3-cuanto-iva) |
| 4 | El reporte del año (Boss final): el Boss es el XML Roto (una factura cortada a la mitad: `ParseError` y el programa entero se cae), que se arregla con `try`/`except ET.ParseError` y `continue`; resúmenes por mes y por proveedor, y `pd.ExcelWriter` con tres hojas más la gráfica del año | [`episodio-4-reporte-anual`](episodio-4-reporte-anual) |

¿Qué quieres para la Temporada 14? Una idea: tu propia app de escritorio, con ventanas y botones. Déjalo en los
comentarios de los videos.
