# El Boss: el Código que Parece Bueno. Se ve perfecto… hasta que lo pruebas.

from segundo_mayor_ia import segundo_mayor  # la función que escribió la IA

assert segundo_mayor([1, 5, 3]) == 3      # el caso normal
assert segundo_mayor([5, 5, 3]) == 3      # con repetidos
assert segundo_mayor([7]) is None         # con uno solo no hay segundo

print("¡La función pasó las 3 pruebas!")
