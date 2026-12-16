# El juez de la carrera: corre a cada lenguaje 5 veces y se queda con la mediana.
# Antes compila los de Java y C:   javac Primos.java   y   gcc -O2 primos.c -o primos
import statistics
import subprocess

CORREDORES = {
    "Python": ["python", "primos.py"],
    "JavaScript": ["node", "primos.js"],
    "C#": ["dotnet", "run", "primos.cs"],
    "Java": ["java", "Primos"],
    "C": ["primos"],
}

for nombre, comando in CORREDORES.items():
    tiempos = []
    for vuelta in range(5):
        salida = subprocess.run(comando, capture_output=True, text=True).stdout
        tiempo = salida.split("Tiempo: ")[1].split(" s")[0]  # el reloj de ADENTRO
        tiempos.append(float(tiempo))
    print(f"{nombre:<10} {tiempos}  mediana: {statistics.median(tiempos):.2f} s")
