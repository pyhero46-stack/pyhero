# Episodio 1: Abre tu primera factura

| Archivo | Qué hace |
| --- | --- |
| `factura.xml` | Una factura DE EJEMPLO de la papelería (datos inventados, sin validez fiscal) |
| `facturas/` | Las 120 facturas de ejemplo del año (las usamos desde el Episodio 2) |
| `abrir.py` | Abre la factura con `ET.parse` y saca la fecha, el subtotal y el total con `get` |
| `boss_namespace_invisible.py` | El Boss: `find("Emisor")` no encuentra nada… |
| `leer_factura.py` | El arreglo: el diccionario `ns`; quién te facturó, su RFC, el total y el folio fiscal (UUID) |
| `mision.py` | Misión resuelta: los conceptos de la factura con `findall` |

## Cómo se corre

```bash
python abrir.py
```

```text
{http://www.sat.gob.mx/cfd/4}Comprobante
Fecha: 2026-03-14T11:42:07
Subtotal: 764.50
Total: 886.82
```

Un XML es texto con etiquetas, como cajas dentro de cajas. La caja grande de una factura es el `Comprobante`; adentro
vienen el `Emisor` (quien te facturó), el `Receptor` (tú), los `Conceptos` (lo que compraste), los `Impuestos` y el
`Complemento` con el `TimbreFiscalDigital` del SAT, que trae el folio fiscal: el **UUID**. Cada caja guarda sus datos
en atributos, y `get` los saca.

## 👾 El Boss: el Namespace Invisible

```text
Traceback (most recent call last):
  File "C:\PyHero\episodio-1-primera-factura\boss_namespace_invisible.py", line 6, in <module>
    print("Quién te facturó:", emisor.get("Nombre"))
                               ^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'get'
```

`raiz.find("Emisor")` regresa `None`: no encontró nada. En el archivo la etiqueta se ve como `cfdi:Emisor`, pero para
Python su nombre completo es `{http://www.sat.gob.mx/cfd/4}Emisor` (el mismo "texto raro" que imprime `raiz.tag`).
El arreglo: un diccionario con el "apellido" de cada prefijo, y pasárselo a `find`.

```python
ns = {"cfdi": "http://www.sat.gob.mx/cfd/4",
      "tfd": "http://www.sat.gob.mx/TimbreFiscalDigital"}
emisor = raiz.find("cfdi:Emisor", ns)
```

```text
Quién te facturó: PAPELERIA LA HOJA FELIZ
Su RFC: PHF150302K21
Total: $ 886.82
Folio fiscal (UUID): 3AB8C535-6B1A-45C7-9FC9-F54D1BAC05B5
```

## 🎯 La misión (resuelta en `mision.py`)

```text
2 x Paquete de hojas carta 500   $  240.00
1 x Caja de plumas 12 piezas     $   75.50
1 x Cartucho de tinta negra      $  449.00
IVA                              $  122.32
TOTAL                            $  886.82
```

## Errores comunes

| Error | Por qué | Arreglo |
| --- | --- | --- |
| `AttributeError: 'NoneType' object has no attribute 'get'` | `find` no encontró la etiqueta (le faltó el namespace, o el nombre está mal escrito) | `find("cfdi:Emisor", ns)`; las mayúsculas cuentan |
| `FileNotFoundError: … 'factura.xml'` | Corriste el script desde otra carpeta | Abre la terminal en la carpeta del episodio |
| `TypeError: unsupported operand type(s) for +: 'float' and 'str'` | `get` siempre regresa texto | `float(raiz.get("Total"))` |
| El timbre sale `None` | El `TimbreFiscalDigital` usa otro prefijo: `tfd` | Agrega `"tfd"` al diccionario y busca `cfdi:Complemento/tfd:TimbreFiscalDigital` |

Lo que sale arriba es lo que imprimieron los scripts de verdad con Python 3.14. Las facturas son de ejemplo.
