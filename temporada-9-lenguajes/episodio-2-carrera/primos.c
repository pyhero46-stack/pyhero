// La carrera: ¿cuántos números primos hay antes de 2,000,000?
#include <stdio.h>
#include <time.h>

int es_primo(int n) {
    if (n < 2) return 0;
    for (int d = 2; d * d <= n; d++) {  // basta con probar hasta la raíz
        if (n % d == 0) return 0;
    }
    return 1;
}

int main(void) {
    clock_t inicio = clock();  // el reloj va POR DENTRO
    int cuantos = 0;
    for (int n = 0; n < 2000000; n++) {
        if (es_primo(n)) cuantos++;
    }
    clock_t fin = clock();

    printf("Primos: %d\n", cuantos);
    printf("Tiempo: %.2f s\n", (double)(fin - inicio) / CLOCKS_PER_SEC);
    return 0;
}
