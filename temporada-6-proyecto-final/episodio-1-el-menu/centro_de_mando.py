import sqlite3

BASE = "pyhero.db"  # la base del Boss de la Temporada 4: las 10 Tiendas PyHero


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
    if opcion == "1":
        ranking()
    elif opcion == "0":
        print("¡Hasta luego, PyHero!")
        corriendo = False
    else:
        print("Esa opción no existe")
