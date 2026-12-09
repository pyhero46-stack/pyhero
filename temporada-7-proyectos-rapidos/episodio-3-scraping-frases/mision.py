# Misión resuelta: solo las frases de un tema (tag). La página de cada tema también tiene botón "Next".

import pandas as pd
import requests
from bs4 import BeautifulSoup

URL = "https://quotes.toscrape.com"  # una página hecha para practicar scraping
TEMA = "love"  # prueba con: life, humor, books, inspirational…

frases = []
pagina = f"/tag/{TEMA}/"  # la página del tema, en lugar de "/"
while pagina:  # mientras haya página que leer
    html = requests.get(URL + pagina, timeout=10).text
    sopa = BeautifulSoup(html, "html.parser")
    for cita in sopa.select(".quote"):
        frases.append({
            "frase": cita.select_one(".text").text,
            "autor": cita.select_one(".author").text,
        })
    siguiente = sopa.select_one(".next a")
    pagina = siguiente["href"] if siguiente else None

print(f"{len(frases)} frases de {TEMA}")
pd.DataFrame(frases).to_excel(f"frases_{TEMA}.xlsx", index=False)
print(f"¡Excel listo: frases_{TEMA}.xlsx!")
