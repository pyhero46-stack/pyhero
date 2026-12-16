// La carrera: ¿cuántos números primos hay antes de 2,000,000?
public class Primos {
    static boolean esPrimo(int n) {
        if (n < 2) return false;
        for (int d = 2; d * d <= n; d++) {  // basta con probar hasta la raíz
            if (n % d == 0) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        long inicio = System.nanoTime();  // el reloj va POR DENTRO
        int cuantos = 0;
        for (int n = 0; n < 2000000; n++) {
            if (esPrimo(n)) cuantos++;
        }
        long fin = System.nanoTime();

        System.out.println("Primos: " + cuantos);
        System.out.printf("Tiempo: %.2f s%n", (fin - inicio) / 1e9);
    }
}
