# Episodio 3: ¿Cuánto IVA pagaste?

| Archivo | Qué hace |
| --- | --- |
| `facturas/` | Las 120 facturas DE EJEMPLO de enero a noviembre (datos inventados, sin validez fiscal) |
| `iva.py` | Saca el subtotal, el IVA y el total de cada factura; las sumas y el IVA de cada proveedor con `groupby` |
| `boss_dolar_disfrazado.py` | El Boss: ¿un servidor de $52.2 al mes? |
| `arreglo.py` | El arreglo: todo en pesos con el `TipoCambio` |
| `mision.py` | Misión resuelta: el resumen de cada proveedor, en pesos, en `resumen_proveedores.xlsx` |

## Cómo se corre

```bash
python iva.py
```

```text
Subtotal: $ 317,436.20
IVA:      $  50,055.55
Total:    $ 367,491.75
Proveedor
INMOBILIARIA LOS PORTALES    31680.00
GASOLINERA EL BUEN CAMINO     5453.65
LIMPIEZA BRILLANTE            4224.00
COMPUTADORAS BIT              3696.93
PAPELERIA LA HOJA FELIZ       3163.53
INTERNET VELOZ DEL NORTE      1758.24
SERVIDORES NUBE MX              79.20
ABARROTES LA ESQUINA             0.00
```

Toda factura es una suma: subtotal + IVA = total. El subtotal y el total van en el `Comprobante`; el IVA, en la caja
`cfdi:Impuestos`, en el atributo `TotalImpuestosTrasladados`. No todo lleva 16%: los abarrotes van con tasa 0%.

## 👾 El Boss: el Dólar Disfrazado

```text
     Fecha          Proveedor  Total Moneda
2026-01-03 SERVIDORES NUBE MX   52.2    USD
2026-02-03 SERVIDORES NUBE MX   52.2    USD
2026-03-03 SERVIDORES NUBE MX   52.2    USD
Un año de servidores: $574.20
```

Las facturas de los servidores vienen en **dólares** (`Moneda="USD"`), y las estábamos sumando como si fueran pesos.
Por suerte la factura trae el `TipoCambio`: a cuánto estaba el dólar ese día. El arreglo: multiplicar por él. Si la
factura es en pesos no lo trae, y `get` regresa el valor por defecto que le damos:

```python
cambio = float(raiz.get("TipoCambio", "1"))  # en pesos no viene: vale 1
```

```text
Subtotal: $ 325,961.28
IVA:      $  51,419.56
Total:    $ 377,380.84
Los servidores, en pesos: $10,463.29 en 11 facturas
```

## 🎯 La misión (resuelta en `mision.py`)

```text
                            Subtotal       IVA      Total  Facturas
Proveedor
INMOBILIARIA LOS PORTALES  198000.00  31680.00  229680.00        11
GASOLINERA EL BUEN CAMINO   34085.31   5453.65   39538.96        35
LIMPIEZA BRILLANTE          26400.00   4224.00   30624.00        11
COMPUTADORAS BIT            23105.83   3696.93   26802.76         3
PAPELERIA LA HOJA FELIZ     19771.98   3163.53   22935.51        19
INTERNET VELOZ DEL NORTE    10989.00   1758.24   12747.24        11
SERVIDORES NUBE MX           9020.08   1443.21   10463.29        11
ABARROTES LA ESQUINA         4589.08      0.00    4589.08        18
```

## Errores comunes

| Error | Por qué | Arreglo |
| --- | --- | --- |
| `TypeError: float() argument must be a string or a real number, not 'NoneType'` | Esa factura no trae el atributo que pediste (por ejemplo, `TipoCambio` en una factura en pesos) | Dale un valor por defecto: `raiz.get("TipoCambio", "1")` |
| `AttributeError: 'NoneType' object has no attribute 'get'` | Una factura sin la caja `cfdi:Impuestos` (por ejemplo, una que no lleva impuestos) | Revisa `if impuestos is not None:` antes de usarla |
| Las sumas no cuadran con tu contador | Facturas en dólares sin convertir, o gemelas | Multiplica por `TipoCambio` y usa `drop_duplicates("UUID")` |

Lo que sale arriba es lo que imprimieron los scripts de verdad con Python 3.14 y pandas 3.0. Las facturas son de
ejemplo, y esto no es asesoría fiscal: para tu declaración, pregúntale a tu contador.
