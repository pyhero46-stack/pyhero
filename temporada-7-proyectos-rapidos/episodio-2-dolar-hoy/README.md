# Episodio 2: El dólar hoy

| Archivo | Qué hace |
| --- | --- |
| `dolar.py` | El código del video: le pregunta el precio del dólar a la API de Frankfurter y convierte tus pesos a dólares, con dos decimales |
| `boss_decimales_infinitos.py` | El Boss: sin formato, el resultado sale con todos los decimales que guarda Python |
| `mision.py` | Misión resuelta: tus pesos en dólares y en euros |

Necesitas `requests` (`pip install requests`), como en el Episodio 1.

```text
> python dolar.py
El dólar hoy (2026-12-09): $19.796 pesos
¿Cuántos pesos quieres cambiar?: 1000
$1,000.00 pesos = $50.52 dólares
```

Tus números van a ser otros: es el tipo de cambio **de hoy**.

## La API de Frankfurter

[Frankfurter](https://frankfurter.dev/) es gratis, no pide clave y usa los tipos de cambio de referencia del
**Banco Central Europeo** (se actualizan cada día hábil). Le preguntas de qué moneda (`from`) a cuál (`to`):

```python
respuesta = requests.get(URL, params={"from": "USD", "to": "MXN"}, timeout=10)
```

y contesta:

```json
{"amount": 1.0, "base": "USD", "date": "2026-12-09", "rates": {"MXN": 19.796}}
```

El precio está adentro de `"rates"`: `datos["rates"]["MXN"]`.

## `float(input(...))`: números con decimales

`int` solo acepta enteros: `int("1550.50")` truena con `ValueError`. `float` acepta decimales:
`float("1550.50")` da `1550.5`.

## Dos `except`

Un `try` puede tener varios `except`, uno por cada cosa que puede salir mal:

```python
except requests.exceptions.RequestException:
    print("No hay conexión con la API: revisa tu internet")
except ValueError:
    print("Eso no es un número")
```

## 👾 El Boss: los Decimales Infinitos

```text
$1000.0 pesos = $50.515255607193374 dólares
```

Una división casi nunca da exacto, y Python imprime **todos** los decimales que guarda (unos 17 dígitos). Y no solo
las divisiones: la computadora guarda los decimales en binario, así que casi nunca son exactos:

```python
>>> 19.8 * 3
59.400000000000006
```

El arreglo va en el f-string: `:,.2f`. La coma separa los miles y `.2f` deja dos decimales (redondeados):

```python
print(f"${pesos:,.2f} pesos = ${dolares:,.2f} dólares")   # $1,000.00 pesos = $50.52 dólares
```

Si necesitas el número redondeado (no solo para imprimirlo), está `round(dolares, 2)` → `50.52`.

## Errores comunes

| Error | Solución |
| --- | --- |
| `ValueError: could not convert string to float: 'mil'` | Escribieron letras: atrápalo con `except ValueError` |
| Escribes `1,000` y dice "Eso no es un número" | `float` no entiende la coma de los miles: escribe `1000` |
| `KeyError: 'rates'` | La API contestó un error (por ejemplo, una moneda que no existe como `"MX"`). Imprime `datos` para ver qué dijo; las monedas van en código de 3 letras: `USD`, `MXN`, `EUR` |
| `ZeroDivisionError` | Dividiste entre cero: revisa que `dolar` sí traiga el precio |
| El resultado sale con muchísimos decimales | Usa `:.2f` en el f-string (o `round(numero, 2)`) |
| `ModuleNotFoundError: No module named 'requests'` | Instálalo: `pip install requests` |

Tipo de cambio: [Frankfurter](https://frankfurter.dev/), con datos del Banco Central Europeo.
