# Episodio 1: Ordena tus archivos

| Archivo | Qué hace |
| --- | --- |
| `reportes_tiendas/` | Los 10 Excel de noviembre, cada uno con el nombre que se le ocurrió a su tienda |
| `listar.py` | Enseña el nombre (`stem`) y la extensión (`suffix`) de cada Excel de la carpeta |
| `simulacro.py` | Dice cómo se llamaría cada archivo (año, mes y ciudad), pero **no mueve nada** |
| `boss_archivo_devorador.py` | El Boss: lo mismo que el simulacro, pero moviendo de verdad con `shutil.move` |
| `ordenar.py` | El arreglo: el nombre de la tienda y `if destino.exists()` antes de mover |
| `descargas_prueba/` y `mision.py` | Misión resuelta: ordenar una carpeta de descargas por tipo |

## Cómo se corre

```bash
python listar.py
```

```text
Copia de Mérida            .xlsx
MONTERREY_ventas_11        .xlsx
polanco final FINAL        .xlsx
Puebla - ventas            .xlsx
reporte gdl noviembre      .xlsx
Reporte_Cancun (2)         .xlsx
tijuana nov 2026           .xlsx
Ventas Centro NOV          .xlsx
ventas León NOV            .xlsx
ventas Querétaro           .xlsx
10 archivos
```

Primero el simulacro (no toca nada):

```bash
python simulacro.py
```

```text
Copia de Mérida.xlsx        -> 2026-11_merida.xlsx
MONTERREY_ventas_11.xlsx    -> 2026-11_monterrey.xlsx
polanco final FINAL.xlsx    -> 2026-11_ciudad-de-mexico.xlsx
Puebla - ventas.xlsx        -> 2026-11_puebla.xlsx
reporte gdl noviembre.xlsx  -> 2026-11_guadalajara.xlsx
Reporte_Cancun (2).xlsx     -> 2026-11_cancun.xlsx
tijuana nov 2026.xlsx       -> 2026-11_tijuana.xlsx
Ventas Centro NOV.xlsx      -> 2026-11_ciudad-de-mexico.xlsx
ventas León NOV.xlsx        -> 2026-11_leon.xlsx
ventas Querétaro.xlsx       -> 2026-11_queretaro.xlsx
```

¿Ya lo viste? `2026-11_ciudad-de-mexico.xlsx` sale **dos veces**.

⚠️ `ordenar.py` y el Boss **mueven** los archivos: después de correrlos, `reportes_tiendas/` queda vacía. Para
repetirlo, vuelve a bajar la carpeta del repo (o, si usas git, `git checkout -- reportes_tiendas`).

## 👾 El Boss: el Archivo Devorador

`boss_archivo_devorador.py` es el simulacro, pero con `shutil.move` en vez de `print`:

```text
...
Ventas Centro NOV.xlsx      -> 2026-11_ciudad-de-mexico.xlsx
ventas León NOV.xlsx        -> 2026-11_leon.xlsx
ventas Querétaro.xlsx       -> 2026-11_queretaro.xlsx
9 archivos en ordenados
```

Entraron 10 y salieron **9**. Centro y Polanco son de la misma ciudad, así que los dos se llamaron
`2026-11_ciudad-de-mexico.xlsx`. Windows nos dio primero a Polanco y luego a Centro, y `shutil.move` puso a Centro
**encima** de Polanco, sin avisar. Las ventas de Polanco ($690,000) ya no están en ninguna parte: la suma de
`ordenados/` bajó de $4,190,000 a $3,500,000.

(En Windows, `Path.rename` en el mismo caso sí truena con `FileExistsError`. `shutil.move` no: copia encima.)

El arreglo, en `ordenar.py`: usar el nombre de la **tienda** (que no se repite) y revisar antes de mover.

```python
    if destino.exists():
        print(f"¡Ojo! {destino.name} ya existe: no lo toco")
        continue
    shutil.move(archivo, destino)
```

```text
...
Ventas Centro NOV.xlsx      -> 2026-11_centro.xlsx
ventas León NOV.xlsx        -> 2026-11_leon.xlsx
ventas Querétaro.xlsx       -> 2026-11_queretaro.xlsx
10 archivos en ordenados
```

## Errores reales que te puedes encontrar

| Lo que ves | Por qué | El arreglo |
| --- | --- | --- |
| `0 archivos` (y ningún error) | Corriste el script desde otra carpeta: `Path("reportes_tiendas")` se busca en la carpeta donde está tu terminal, y si no existe, `glob` no encuentra nada… sin avisar | Entra a la carpeta del episodio (`cd`) antes de correrlo |
| `` ImportError: `Import openpyxl` failed.  Use pip or conda to install the openpyxl package. `` | pandas necesita openpyxl para leer Excel | `pip install openpyxl` |
| `PermissionError: [WinError 32] El proceso no tiene acceso al archivo porque está siendo utilizado por otro proceso` | Ese Excel está abierto en otro programa. Ojo: `shutil.move` alcanza a dejar una **copia** en `ordenados/` y el original se queda | Cierra el Excel y vuelve a correrlo (el `if destino.exists()` se salta la copia que ya quedó) |

## Misión resuelta

`mision.py` ordena `descargas_prueba/` por tipo de archivo. Con `SIMULACRO = True` solo dice qué haría:

```text
[simulacro] captura 2026-11-30.png -> imagenes/
[simulacro] clientes.csv           -> excel/
[simulacro] foto de la tienda.jpg  -> imagenes/
[simulacro] LOGO PyHero.PNG        -> imagenes/
[simulacro] notas.txt              -> documentos/
[simulacro] pendientes.docx        -> documentos/
[simulacro] precios.xlsx           -> excel/
[simulacro] recibo luz.pdf         -> documentos/
[simulacro] respaldo viejo.zip     -> otros/
```

Cuando se vea bien, cámbialo a `SIMULACRO = False` y los mueve de verdad. Fíjate en `LOGO PyHero.PNG`: la extensión
viene en mayúsculas, y por eso el código usa `archivo.suffix.lower()`. Lo que no está en el diccionario
(`respaldo viejo.zip`) se va a `otros/`.
