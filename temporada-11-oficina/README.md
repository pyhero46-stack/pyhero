# 🗂️ Temporada 11: Automatiza tu oficina

Cada fin de mes, las 10 Tiendas PyHero mandan su Excel de ventas a la oficina… y cada una le pone el nombre que
se le ocurre (`ventas León NOV.xlsx`, `polanco final FINAL.xlsx`, `Reporte_Cancun (2).xlsx`). Alguien pasa la
mañana ordenándolos, juntándolos, haciendo cartas y mandando el reporte. En esta temporada, **Python lo hace solo**.

Antes de empezar:

```bash
pip install pandas openpyxl python-docx fpdf2
```

(pandas y openpyxl ya los tienes desde el [Nivel 5](../nivel-5-pandas-excel).)

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | Ordena tus archivos: `pathlib` (`Path`, `glob`, `stem`, `suffix`), un simulacro antes de mover nada y `shutil.move`; el Boss es el Archivo Devorador (dos archivos con el mismo nombre nuevo: `shutil.move` pisa el primero sin avisar), que se arregla con `if destino.exists()` | [`episodio-1-ordena-archivos`](episodio-1-ordena-archivos) |
| 2 | Junta 10 Excel en uno: `pd.read_excel` en un `for`, `pd.concat`, el resumen con `groupby` y un Excel de dos hojas con formato (`ExcelWriter` y openpyxl); el Boss es el Excel que se Come a Sí Mismo (guardado en la misma carpeta, el total crece cada vez que lo corres), que se arregla guardando en `reporte/` | [`episodio-2-junta-excel`](episodio-2-junta-excel) |
| 3 | Cartas en Word y constancias en PDF: una carta por tienda con una plantilla de Word (`python-docx`, huecos `{{tienda}}`, `{{ventas}}` y `{{lugar}}`) y una constancia en PDF (`fpdf2`); el Boss es el Formato Fantasma (`parrafo.text = …` borra las negritas y el color), que se arregla cambiando el texto pedazo por pedazo (`parrafo.runs`) | [`episodio-3-cartas-y-pdf`](episodio-3-cartas-y-pdf) |
| 4 | El robot de la oficina (Boss final): `robot.py` ordena, junta, hace un reporte en PDF con la gráfica (`plt.savefig` + `pdf.image`) y lo manda por correo con el PDF adjunto; el Programador de tareas de Windows lo arranca el día 1 de cada mes. El Boss es el Robot Perdido (con rutas relativas, arrancado desde `C:\Windows\System32` no encuentra ningún reporte), que se arregla con `CARPETA = Path(__file__).parent` | [`episodio-4-robot-oficina`](episodio-4-robot-oficina) |

Los Excel de las tiendas son datos de ejemplo: las ventas de cada día de noviembre, que suman lo mismo que
`pyhero.db` de la [Temporada 6](../temporada-6-proyecto-final) (total: $4,190,000).
