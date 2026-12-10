# El arreglo: esta la escribimos nosotros (la IA "la arregló" escondiendo el error).

def segundo_mayor(numeros):
    distintos = sorted(set(numeros), reverse=True)  # sin repetidos, de mayor a menor
    if len(distintos) < 2:
        return None                                 # no hay segundo
    return distintos[1]


assert segundo_mayor([1, 5, 3]) == 3      # el caso normal
assert segundo_mayor([5, 5, 3]) == 3      # con repetidos
assert segundo_mayor([7]) is None         # con uno solo no hay segundo

print("¡La función pasó las 3 pruebas!")
