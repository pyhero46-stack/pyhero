import sqlite3

# Boss: el Usuario Travieso
# Sin try/except, si escribes "mil" donde va un número, int() no puede convertirlo:
# el programa truena con ValueError y se cierra todo el Centro de Mando.
BASE = "pyhero.db"


def mostrar_menu():
    print()
    print("=== CENTRO DE MANDO PYHERO ===")
    print("1. Ranking de tiendas")
    print("2. Registrar una venta")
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


def registrar():
    """Le suma una venta a una tienda."""
    conexion = sqlite3.connect(BASE)
    cursor = conexion.cursor()
    cursor.execute("SELECT nombre FROM sucursales")
    tiendas = cursor.fetchall()
    numero = 1
    for tienda in tiendas:
        print(f"{numero}. {tienda[0]}")
        numero += 1
    eleccion = int(input("¿Cuál tienda?: "))
    venta = int(input("¿Cuánto vendió?: "))  # ¡si escribes "mil", aquí truena!
    nombre = tiendas[eleccion - 1][0]
    cursor.execute("UPDATE sucursales SET ventas = ventas + ? WHERE nombre = ?", (venta, nombre))
    conexion.commit()
    print(f"¡Listo! {nombre} vendió ${venta:,} más")
    conexion.close()


corriendo = True
while corriendo:
    mostrar_menu()
    opcion = input("Elige una opción: ")
    if opcion == "1":
        ranking()
    elif opcion == "2":
        registrar()
    elif opcion == "0":
        print("¡Hasta luego, PyHero!")
        corriendo = False
    else:
        print("Esa opción no existe")
