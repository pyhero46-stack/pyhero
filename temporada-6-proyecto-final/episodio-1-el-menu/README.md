# Episodio 1: El plan y el menú

| Archivo | Qué hace |
| --- | --- |
| `centro_de_mando.py` | El código del video: el menú con el ranking de las tiendas |
| `boss_menu_infinito.py` | El Boss: compara con números y el menú nunca obedece (ni se cierra) |
| `mision.py` | Misión resuelta: la opción 2, el total de ventas |
| `pyhero.db` | La base de datos del Boss de la Temporada 4: las 10 Tiendas PyHero |

Córrelo **desde esta carpeta** (la base tiene que estar junto al `.py`):

```text
> python centro_de_mando.py

=== CENTRO DE MANDO PYHERO ===
1. Ranking de tiendas
0. Salir
Elige una opción: 1
1. Tienda PyHero Centro: $820,000
2. Tienda PyHero Polanco: $690,000
3. Tienda PyHero Monterrey: $610,000
...
```

## `input()`: el programa te pregunta

```python
opcion = input("Elige una opción: ")
```

`input` escribe la pregunta, se espera a que teclees algo y aprietes Enter, y te regresa lo que escribiste.
**Siempre regresa texto** (aunque escribas un número).

## El loop del menú

Es igualito al game loop de la Temporada 5: da vueltas mientras `corriendo` sea `True`, y la opción 0 lo vuelve
`False`.

```python
corriendo = True
while corriendo:
    mostrar_menu()
    opcion = input("Elige una opción: ")
    if opcion == "1":
        ranking()
    elif opcion == "0":
        print("¡Hasta luego, PyHero!")
        corriendo = False
    else:
        print("Esa opción no existe")
```

## La coma que separa los miles

```python
print(f"${820000:,}")   # $820,000
```

Dentro de las llaves de un f-string, `:,` le pone la coma de los miles al número.

## 👾 El Boss: el Menú Infinito

En `boss_menu_infinito.py` el menú compara con **números**: `if opcion == 1:`. Pero `input` regresa **texto**, y el
texto `"1"` no es igual al número `1`:

```python
>>> "1" == 1
False
```

Ninguna opción funciona y el menú nunca se cierra. Para salir de un programa atorado, aprieta **Ctrl + C**: Python
lo corta con un `KeyboardInterrupt`. El arreglo: compara con texto, con sus comillas (`opcion == "1"`).

## Errores comunes

| Error | Solución |
| --- | --- |
| `sqlite3.OperationalError: no such table: sucursales` | No encontró la base: corre el programa desde esta carpeta (`cd`), donde está `pyhero.db`. Si no la encuentra, `connect` crea una base nueva y vacía |
| Escribes 1 y dice "Esa opción no existe" | Estás comparando con el número `1`: `input` regresa texto, compara con `"1"` |
| El menú nunca se cierra | La opción 0 tiene que poner `corriendo = False` (y fíjate que también compare con `"0"`, con comillas). Para salir ya: Ctrl + C |
| `KeyboardInterrupt` | No es un error de tu código: apretaste Ctrl + C y Python cortó el programa |
| `ValueError: Cannot specify ',' with 's'.` | Usaste `:,` con un texto: la coma de los miles solo funciona con números |
| `sqlite3.OperationalError: no such column: venta` (misión) | La columna se llama `ventas`, con s: `SELECT SUM(ventas) FROM sucursales` |
