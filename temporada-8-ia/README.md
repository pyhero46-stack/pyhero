# 🤖 Temporada 8: La IA como tu compañera de programación

Una IA que corre **en tu computadora**, gratis, sin clave y sin mandar tus datos a nadie: [Ollama](https://ollama.com).
Le hablas desde Python con el mismo `requests` de la Temporada 7. La idea de toda la temporada: la IA te ayuda
muchísimo… pero se equivoca. **Tú revisas.**

Antes de empezar:

1. Instala Ollama desde [ollama.com/download](https://ollama.com/download) (Windows, Mac o Linux).
2. Baja el modelo del curso (pesa unos 2 GB; corre en cualquier PC con 8 GB de RAM, aunque no tenga tarjeta de video):

```bash
ollama pull qwen2.5:3b
```

3. Si no los tienes: `pip install requests pandas openpyxl`.

| Episodio | Tema | Carpeta |
| --- | --- | --- |
| 1 | Tu IA local desde Python: `requests.post` a Ollama con `json=`, `"stream": False`, `["response"]`; la IA no conoce tus datos y se equivoca al comparar: las cuentas las hace Python (SQL) y las palabras, la IA | [`episodio-1-ia-local`](episodio-1-ia-local) |
| 2 | Prompts que sí funcionan: rol + datos + formato, `temperature`, las 100 frases de la T7 clasificadas a Excel; la IA contesta el JSON envuelto en ```` ```json ```` y `json.loads` truena: `"format": "json"` y `try/except` | [`episodio-2-prompts`](episodio-2-prompts) |
| 3 | La IA como copiloto: pedirle una función (`re.search` saca el código), que te explique un error real, y probar todo con `assert`; su función truena y al "arreglarla" esconde el error: el arreglo lo escribes tú | [`episodio-3-copiloto`](episodio-3-copiloto) |
| 4 | Boss final, el asistente del Centro de Mando: le preguntas en español, la IA escribe el SQL, Python lo corre y la IA lo explica; la IA escribe un `DELETE` que borra 6 tiendas: dos candados (solo `SELECT` y la base en solo lectura, `mode=ro`) | [`episodio-4-asistente`](episodio-4-asistente) |

Cada carpeta trae el código del video, listo para correr, y la misión resuelta.
