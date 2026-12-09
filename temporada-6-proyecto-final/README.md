# 🕹️ Temporada 6: Proyecto final, el Centro de Mando PyHero

El proyecto final del curso: **un solo programa** que maneja las 10 Tiendas PyHero de las Temporadas 3 y 4, con un
menú en la terminal. Junta todo lo que aprendiste: `input` e `if` (Niveles 1 y 2), un loop (Nivel 3), funciones
(Nivel 4), Pandas (Nivel 5), gráficas (Temporada 2), mapas (Temporada 3) y bases de datos (Temporada 4).

```text
=== CENTRO DE MANDO PYHERO ===
1. Ranking de tiendas
2. Registrar una venta
3. Gráfica de ventas
4. Mapa de tiendas
5. Reporte completo
0. Salir
```

Cada episodio le agrega opciones al menú. La base de datos `pyhero.db` (la del Boss de la Temporada 4) viene en
la carpeta de cada episodio.

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | El plan y el menú: `input()`, el loop `while corriendo`, una función por opción y el ranking desde la base | [`episodio-1-el-menu`](episodio-1-el-menu) |
| 2 | Registrar una venta: `int(input(...))`, `UPDATE ... SET ventas = ventas + ?`, `commit()` y `try/except` para el usuario travieso | [`episodio-2-registrar-venta`](episodio-2-registrar-venta) |
| 3 | Gráfica y mapa desde la base: `pd.read_sql`, gráfica de barras, mapa de Folium que se abre solo con `webbrowser.open` y la carpeta `reporte/` con `os.makedirs` | [`episodio-3-grafica-y-mapa`](episodio-3-grafica-y-mapa) |
| 4 | El reporte completo (Boss final): un Excel de dos hojas con `pd.ExcelWriter`, la gráfica y el mapa en una carpeta con la fecha (`datetime.now().strftime`) y la opción Descanso con tu juego | [`episodio-4-reporte-completo`](episodio-4-reporte-completo) |

Cada carpeta trae el código del video, listo para correr, y la misión resuelta.
