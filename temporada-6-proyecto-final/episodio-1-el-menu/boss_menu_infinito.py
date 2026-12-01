import sqlite3

# Boss: el Menú Infinito
# input() siempre regresa TEXTO: "0" no es igual al número 0.
# Ninguna opción funciona y el menú nunca se cierra.
# Para salir, aprieta Ctrl + C en la terminal.
BASE = "pyhero.db"


def mostrar_menu():
    print()
    print("=== CENTRO DE MANDO PYHERO ===")
    print("1. Ranking de tiendas")
    print("0. Salir")


def ranking():
    """Las tiendas, de la que más vende a la que menos."""
    conexion = sqlite3.connect(BASE)
    cursor = conexion.cursor()
    cursor.execute("SELECT nombre, ventas FROM sucursales ORDER BY ventas DESC")
    lugar = 1
    for nombre, ventas in cursor.fetchall():
        print(f"{lugar}. {nombre}: ${ventas:,}")
        lugar += 1
    conexion.close()


corriendo = True
while corriendo:
    mostrar_menu()
    opcion = input("Elige una opción: ")
    if opcion == 1:  # ¡el número 1, no el texto "1"!
        ranking()
    elif opcion == 0:
        print("¡Hasta luego, PyHero!")
        corriendo = False
    else:
        print("Esa opción no existe")
