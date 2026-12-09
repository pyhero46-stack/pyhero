# El Boss: las Páginas Escondidas. Solo lee la primera página: 10 frases… de 100.

import pandas as pd
import requests
from bs4 import BeautifulSoup

URL = "https://quotes.toscrape.com"  # una página hecha para practicar scraping

frases = []
print(f"Leyendo {URL}")
html = requests.get(URL, timeout=10).text  # el HTML de la página, como texto
sopa = BeautifulSoup(html, "html.parser")  # BeautifulSoup lo entiende
for cita in sopa.select(".quote"):  # cada cajita con una frase
    frases.append({
        "frase": cita.select_one(".text").text,
        "autor": cita.select_one(".author").text,
    })

print(f"{len(frases)} frases")
pd.DataFrame(frases).to_excel("frases.xlsx", index=False)
print("¡Excel listo: frases.xlsx!")
