// La carrera: ¿cuántos números primos hay antes de 2,000,000?
using System.Diagnostics;

static bool EsPrimo(int n)
{
    if (n < 2) return false;
    for (int d = 2; d * d <= n; d++)  // basta con probar hasta la raíz
    {
        if (n % d == 0) return false;
    }
    return true;
}

var reloj = Stopwatch.StartNew();  // el reloj va POR DENTRO
int cuantos = 0;
for (int n = 0; n < 2000000; n++)
{
    if (EsPrimo(n)) cuantos++;
}
reloj.Stop();

Console.WriteLine($"Primos: {cuantos}");
Console.WriteLine($"Tiempo: {reloj.Elapsed.TotalSeconds:F2} s");
