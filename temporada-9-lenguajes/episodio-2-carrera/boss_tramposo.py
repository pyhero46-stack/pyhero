# Boss: el Benchmark Tramposo. Mide con un reloj de AFUERA... y una sola vez.
import subprocess
import time

inicio = time.perf_counter()
subprocess.run(["dotnet", "run", "primos.cs"])  # corre el programa de C#
fin = time.perf_counter()

print(f"Reloj de afuera: {fin - inicio:.2f} s")
