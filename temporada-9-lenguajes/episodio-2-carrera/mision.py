# La carrera: ¿cuántos números primos hay antes de 5,000,000?
import time


def es_primo(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:  # basta con probar hasta la raíz
        if n % d == 0:
            return False
        d += 1
    return True


inicio = time.perf_counter()  # el reloj va POR DENTRO
cuantos = 0
for n in range(5_000_000):
    if es_primo(n):
        cuantos += 1
fin = time.perf_counter()

print(f"Primos: {cuantos}")
print(f"Tiempo: {fin - inicio:.2f} s")
