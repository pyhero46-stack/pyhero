# La tabla final de la Temporada 9, con los datos REALES de los episodios 1, 2 y 3
LENGUAJES = [
    # nombre,      líneas, pasos, carrera (s), si algo sale mal
    ("Python",      4, 1, 10.78, "truena y te dice qué pasó"),
    ("JavaScript",  4, 1, 0.25, "sigue con NaN o undefined"),
    ("C#",          4, 1, 0.34, "truena y te dice qué pasó"),
    ("Java",        8, 2, 0.25, "truena y te dice qué pasó"),
    ("C",           9, 2, 0.25, "sigue con basura o se cierra"),
]


def ganadores(columna):
    """Los que tienen el número más chico en esa columna (menos es mejor)."""
    mejor = min(fila[columna] for fila in LENGUAJES)
    return [fila[0] for fila in LENGUAJES if fila[columna] == mejor]


print(f"{'Lenguaje':<11}{'Líneas':>7}{'Pasos':>6}{'Carrera':>9}  Si algo sale mal")
for nombre, lineas, pasos, segundos, falla in LENGUAJES:
    print(f"{nombre:<11}{lineas:>7}{pasos:>6}{segundos:>8.2f}s  {falla}")

print()
print("Menos líneas:", ", ".join(ganadores(1)))
print("Menos pasos: ", ", ".join(ganadores(2)))
print("Más rápidos: ", ", ".join(ganadores(3)))
