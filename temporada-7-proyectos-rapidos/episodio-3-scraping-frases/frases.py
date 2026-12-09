import pandas as pd
import requests
from bs4 import BeautifulSoup

URL = "https://quotes.toscrape.com"  # una página hecha para practicar scraping

frases = []
pagina = "/"
while pagina:  # mientras haya página que leer
    print(f"Leyendo {URL + pagina}")
    html = requests.get(URL + pagina, timeout=10).text  # el HTML de la página, como texto
    sopa = BeautifulSoup(html, "html.parser")  # BeautifulSoup lo entiende
    for cita in sopa.select(".quote"):  # cada cajita con una frase
        frases.append({
            "frase": cita.select_one(".text").text,
            "autor": cita.select_one(".author").text,
        })
    siguiente = sopa.select_one(".next a")  # el botón "Next →"
    pagina = siguiente["href"] if siguiente else None  # en la última página no hay

print(f"{len(frases)} frases")
pd.DataFrame(frases).to_excel("frases.xlsx", index=False)
print("¡Excel listo: frases.xlsx!")
