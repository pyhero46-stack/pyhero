import sqlite3

# Misión resuelta: que no acepte ventas negativas ni de cero.
BASE = "pyhero.db"  # la base del Boss de la Temporada 4: las 10 Tiendas PyHero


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
    """Le suma una venta a una tienda (solo si es mayor que cero)."""
    conexion = sqlite3.connect(BASE)
    cursor = conexion.cursor()
    cursor.execute("SELECT nombre FROM sucursales")
    tiendas = cursor.fetchall()
    numero = 1
    for tienda in tiendas:
        print(f"{numero}. {tienda[0]}")
        numero += 1
    try:
        eleccion = int(input("¿Cuál tienda?: "))
        venta = int(input("¿Cuánto vendió?: "))
        if venta <= 0:
            print("La venta tiene que ser mayor que cero")
        else:
            nombre = tiendas[eleccion - 1][0]  # las listas cuentan desde 0: la tienda 1 está en el lugar 0
            cursor.execute("UPDATE sucursales SET ventas = ventas + ? WHERE nombre = ?", (venta, nombre))
            conexion.commit()
            print(f"¡Listo! {nombre} vendió ${venta:,} más")
    except ValueError:
        print("Eso no es un número")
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
