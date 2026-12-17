# Temporada 13 · Episodio 4 · MISIÓN (resuelta): la opción "Buscar facturas" del Centro de Mando
# Primero corre reporte_anual.py: crea reporte_2026.xlsx
import pandas as pd

tabla = pd.read_excel("reporte_2026.xlsx", sheet_name="Facturas")

print("=== CENTRO DE MANDO PYHERO · BUSCAR FACTURAS ===")
buscar = input("¿Qué proveedor buscas? ").upper()
encontradas = tabla[tabla["Proveedor"].str.contains(buscar)]

if encontradas.empty:
    print("No encontré facturas de", buscar)
else:
    for _, f in encontradas.tail(5).iterrows():  # las 5 más recientes
        print(f"{f['Fecha']}  {f['Proveedor']:26} ${f['Total']:>10,.2f}")
    print(f"{len(encontradas)} facturas, en total ${encontradas['Total'].sum():,.2f}")
