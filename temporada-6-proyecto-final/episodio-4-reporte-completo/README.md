# Episodio 4: El reporte completo (Boss final)

| Archivo | Qué hace |
| --- | --- |
| `centro_de_mando.py` | El código del video: el Centro de Mando terminado, con la opción 5 (reporte completo: Excel, gráfica y mapa en una carpeta con la fecha de hoy) |
| `boss_reporte_que_se_borra.py` | El Boss: guarda el reporte siempre en la misma carpeta, y el de mañana se escribe encima del de hoy |
| `mision.py` | Misión resuelta: una opción 6, Descanso, que abre tu juego de la Temporada 5 |
| `pyhero.db` | La base de datos del Boss de la Temporada 4: las 10 Tiendas PyHero |
| `juego.py`, `*.png`, `*.wav` | El juego del Episodio 4 de la Temporada 5, para la misión |

Necesitas Pandas, Matplotlib, Folium y openpyxl (`pip install pandas matplotlib folium openpyxl`, o el
`requirements.txt` del repo); para la misión, también `pip install pygame-ce`. Córrelo **desde esta carpeta** (la
base tiene que estar junto al `.py`).

```text
> python centro_de_mando.py

=== CENTRO DE MANDO PYHERO ===
1. Ranking de tiendas
2. Registrar una venta
3. Gráfica de ventas
4. Mapa de tiendas
5. Reporte completo
0. Salir
Elige una opción: 5
¡Excel listo! reporte_2026-12-09/ventas.xlsx
¡Gráfica lista! reporte_2026-12-09/ventas.png
¡Mapa listo! reporte_2026-12-09/mapa.html
¡Reporte completo en la carpeta reporte_2026-12-09!
```

(La carpeta lleva la fecha del día en que lo corres.)

## Un Excel con dos hojas

```python
with pd.ExcelWriter(f"{carpeta}/ventas.xlsx") as excel:
    ranking.to_excel(excel, sheet_name="Ranking", index=False)
    por_ciudad.to_excel(excel, sheet_name="Por ciudad", index=False)
```

`to_excel` solito hace un Excel de **una** hoja. Con `pd.ExcelWriter` abres el Excel una vez y cada `to_excel` le
agrega una hoja con su `sheet_name`. El `with` lo cierra solito cuando termina el bloque (el Excel se guarda ahí).

- **Ranking:** las tiendas de la que más vende a la que menos (`sort_values("ventas", ascending=False)`).
- **Por ciudad:** `groupby("ciudad")["ventas"].sum()`, como en el Nivel 5. La Ciudad de México tiene dos tiendas
  (Centro y Polanco), así que sale con las dos sumadas: $1,510,000.

## Una función, muchas carpetas

`grafica_ventas` y `mapa_tiendas` ahora reciben la carpeta como **parámetro** (Nivel 4). Las opciones 3 y 4 les dan
`"reporte"`, y el reporte completo, la carpeta con la fecha:

```python
grafica_ventas("reporte")     # opción 3
grafica_ventas(carpeta)       # dentro de reporte_completo()
```

## 👾 El Boss final: el Reporte que se Borra

Si el reporte va siempre a la misma carpeta, el de mañana se escribe **encima** del de hoy. Python no avisa: el
reporte de ayer simplemente desaparece. Pruébalo con `boss_reporte_que_se_borra.py`: saca el reporte (5), registra
una venta (2) y sácalo otra vez. En `reporte/` solo queda el último.

El arreglo: la fecha en el nombre de la carpeta, con `datetime`:

```python
from datetime import datetime

hoy = datetime.now().strftime("%Y-%m-%d")  # 2026-12-09
carpeta = f"reporte_{hoy}"
```

`datetime.now()` es el momento exacto en que corres el programa, y `strftime` lo convierte en texto con el formato
que tú le pides: `%Y` el año, `%m` el mes y `%d` el día. Así cada día tiene su carpeta y ninguna se borra
(año-mes-día, para que en tu explorador de archivos salgan en orden).

## Misión: la opción Descanso

```python
subprocess.run([sys.executable, "juego.py"])
```

`subprocess.run` corre otro programa de Python y **espera** a que lo cierres: cierras el juego y vuelves al menú.
`sys.executable` es el mismo Python con el que corre el menú (así funciona igual en Windows, Mac y Linux).

## Errores comunes

| Error | Solución |
| --- | --- |
| `ModuleNotFoundError: No module named 'openpyxl'` | Pandas lo necesita para escribir Excel: `pip install openpyxl` |
| `PermissionError: [Errno 13] Permission denied: 'reporte_.../ventas.xlsx'` | Tienes ese Excel abierto: ciérralo y vuelve a sacar el reporte |
| El Excel sale con una sola hoja | Los dos `to_excel` tienen que ir **dentro** del `with` (con sangría) y con `sheet_name` distinto |
| `TypeError: grafica_ventas() missing 1 required positional argument: 'carpeta'` | Ahora la función pide la carpeta: `grafica_ventas("reporte")` |
| `OSError: [WinError 123] ... 'reporte_2026-12-09 14:27:40.052937'` | Te faltó el `.strftime("%Y-%m-%d")`: sin él sale la hora completa, y Windows no acepta los `:` en el nombre de una carpeta |
| `AttributeError: module 'datetime' has no attribute 'now'` | Escribiste `import datetime`: usa `from datetime import datetime` |
| En la misión: `No module named 'pygame'` | Instala `pip install pygame-ce`, y corre el menú desde esta carpeta (el juego busca sus `.png` y `.wav` aquí) |
