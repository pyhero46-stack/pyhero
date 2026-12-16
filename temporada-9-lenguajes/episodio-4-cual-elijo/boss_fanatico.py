# Boss: el Fanático del Lenguaje. Para él, la respuesta siempre es la misma.
def el_mejor(proyecto):
    return "Python"  # ¡para TODO!


for proyecto in ["analizar datos", "una página web", "un videojuego", "una app de Android", "un robot"]:
    print(f"Para {proyecto}: {el_mejor(proyecto)}")
