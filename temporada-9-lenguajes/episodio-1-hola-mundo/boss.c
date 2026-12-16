#include <stdio.h>

int main(void) {
    char nombre[] = "PyHero";
    int edad = "15"; // ¡con comillas: es texto!
    printf("Hola, %s!\n", nombre);
    printf("La suma: %d + 5 = %d\n", edad, edad + 5);
    return 0;
}
