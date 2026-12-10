def segundo_mayor(numeros):
    if len(numeros) < 2:
        return None  # No hay suficientes elementos para encontrar el segundo mayor
    mayores = [max(numeros)]
    for num in numeros:
        if num > mayores[0] and num != mayores[0]:
            mayores.append(num)
    return mayores[1] if mayores else None
