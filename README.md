# Chatbot de datos de México

Chatbot en español que responde con datos reales de México: tipo de cambio, clima e inflación.

Sin claves de API para empezar: usa APIs públicas gratuitas.

## Qué responde

- **Tipo de cambio:** `¿cuánto está el dólar?` o `tipo de cambio`
  - Fuente: Frankfurter API (`api.frankfurter.app`), USD → MXN.
- **Clima:** `clima en Atlacomulco`, `clima en Ciudad de México`, `clima en Guadalajara` o `clima en Monterrey`
  - Fuente: Open-Meteo, sin clave.
- **Inflación:** explica que el dato oficial es del INEGI y que para consultarlo en vivo se necesita una clave de la API del INEGI.
  - Para activarlo, pon tu clave en la variable de entorno `INEGI_TOKEN` (ver `chatbot.py`).

## Cómo usarlo

```bash
python3 chatbot.py
```

Ejemplos dentro del chatbot:

```text
Tú: ¿cuánto está el dólar?
Tú: clima en Atlacomulco
Tú: ayuda
Tú: salir
```

## Archivos

- `chatbot.py` — chatbot de consola, solo usa la biblioteca estándar de Python.
- `requirements.txt` — sin dependencias externas.
- `.gitignore` — archivos de Python a ignorar.

## Próximos pasos

- Conectar la API del SIE / Banxico para el tipo de cambio oficial.
- Conectar la API del INEGI para inflación y canasta básica.
- Hacer una versión web con Streamlit o Flask.
