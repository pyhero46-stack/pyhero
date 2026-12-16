# El arreglo: cada proyecto, con el lenguaje que mejor le queda (y por qué)
USOS = {
    "analizar datos": ("Python", "Pandas, gráficas e IA; lo escribes rapidísimo"),
    "una página web": ("JavaScript", "es el lenguaje de los navegadores"),
    "un videojuego": ("C#", "es el lenguaje de Unity"),
    "una app de Android": ("Java", "Android nació con Java"),
    "un robot": ("C", "el más rápido, y cabe en chips pequeñitos"),
}

for proyecto, (lenguaje, porque) in USOS.items():
    print(f"Para {proyecto}: {lenguaje} ({porque})")
