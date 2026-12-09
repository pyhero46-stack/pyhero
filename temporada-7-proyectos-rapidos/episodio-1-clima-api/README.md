# Episodio 1: El clima con una API

| Archivo | Qué hace |
| --- | --- |
| `clima.py` | El código del video: le pregunta el clima de la Ciudad de México a la API de Open-Meteo (con `try/except` por si no hay internet) |
| `boss_internet_caido.py` | El Boss: sin `try/except`, si no hay internet el programa truena con un `ConnectionError` larguísimo |
| `mision.py` | Misión resuelta: el clima de las 10 Tiendas PyHero, con las coordenadas de `pyhero.db` |
| `pyhero.db` | La base de datos de la Temporada 4: las 10 Tiendas PyHero (para la misión) |

Primero instala `requests` (solo una vez):

```bash
pip install requests
```

```text
> python clima.py
Clima en Ciudad de México (2026-12-09T15:15)
Temperatura: 24.4 °C
Viento: 4.4 km/h
```

Tus números van a ser otros: es el clima **de este momento**.

## ¿Qué es una API?

Es como el mesero de un restaurante: tú no entras a la cocina, le pides algo y te lo trae. Tu programa le pide el
clima a [Open-Meteo](https://open-meteo.com/) con una dirección de internet, y la API contesta con **JSON**: texto con
forma de diccionario de Python. Open-Meteo es gratis y no pide clave.

Datos del clima: [Open-Meteo.com](https://open-meteo.com/) (licencia CC BY 4.0).

## `requests.get` con `params` y `timeout`

```python
respuesta = requests.get(URL, params=params, timeout=10)
datos = respuesta.json()
```

- `params` es un diccionario con lo que le preguntas. `requests` lo pega a la dirección por ti:
  `...forecast?latitude=19.43&longitude=-99.13&current=temperature_2m,wind_speed_10m...`
- `timeout=10`: si en 10 segundos no contesta, se rinde (sin él, se puede quedar esperando para siempre).
- `.json()` convierte la respuesta en un diccionario de Python.

## Un diccionario adentro de otro

Así contesta la API (recortado):

```json
{
  "timezone": "America/Mexico_City",
  "current": {
    "time": "2026-12-09T15:15",
    "temperature_2m": 24.4,
    "wind_speed_10m": 4.4
  }
}
```

Lo de este momento está adentro de `"current"`. Por eso primero sacas `datos["current"]`, y de ahí la temperatura:

```python
actual = datos["current"]
print(actual["temperature_2m"])  # 24.4
```

## 👾 El Boss: el Internet Caído

Sin internet, `requests.get` no encuentra el servidor y el programa truena con un error larguísimo. Hasta abajo
está lo importante:

```text
requests.exceptions.ConnectionError: HTTPSConnectionPool(host='api.open-meteo.com', port=443): Max retries exceeded ...
(Caused by NameResolutionError(... Failed to resolve 'api.open-meteo.com' ([Errno 11001] getaddrinfo failed)"))
```

El arreglo es el `try/except` de la Temporada 6. `requests.exceptions.RequestException` atrapa **todos** los errores
de internet (sin conexión, o una API que no contesta a tiempo):

```python
try:
    respuesta = requests.get(URL, params=params, timeout=10)
    ...
except requests.exceptions.RequestException:
    print("No hay conexión con la API: revisa tu internet y vuelve a intentar")
```

## Errores comunes

| Error | Solución |
| --- | --- |
| `ModuleNotFoundError: No module named 'requests'` | Instálalo: `pip install requests` |
| `requests.exceptions.ConnectionError` | No hay internet (o la API está caída). Revisa tu conexión; y pon el `requests.get` dentro de un `try/except` |
| `requests.exceptions.SSLError` (`CERTIFICATE_VERIFY_FAILED`) | Tu antivirus revisa las conexiones seguras y Python no reconoce su certificado. Instala `pip install truststore` y agrega al inicio: `import truststore` y `truststore.inject_into_ssl()` |
| `KeyError: 'current'` | La API contestó otra cosa (por ejemplo un error). Imprime `datos` completo para ver qué regresó, y revisa los `params` |
| `KeyError: 'temperature'` | El nombre va exacto como viene en el JSON: `temperature_2m` |
| `sqlite3.OperationalError: no such table: sucursales` | En la misión: corre el programa desde esta carpeta, donde está `pyhero.db` |
