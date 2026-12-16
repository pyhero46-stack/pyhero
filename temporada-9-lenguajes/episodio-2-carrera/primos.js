// La carrera: ¿cuántos números primos hay antes de 2,000,000?
function esPrimo(n) {
  if (n < 2) return false;
  for (let d = 2; d * d <= n; d++) {  // basta con probar hasta la raíz
    if (n % d === 0) return false;
  }
  return true;
}

const inicio = performance.now();  // el reloj va POR DENTRO
let cuantos = 0;
for (let n = 0; n < 2000000; n++) {
  if (esPrimo(n)) cuantos++;
}
const fin = performance.now();

console.log(`Primos: ${cuantos}`);
console.log(`Tiempo: ${((fin - inicio) / 1000).toFixed(2)} s`);
