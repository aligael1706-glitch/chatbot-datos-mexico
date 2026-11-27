"""Chatbot de datos de México.

Responde en español sobre tipo de cambio y clima con datos reales
de APIs públicas gratuitas. Solo usa la biblioteca estándar de Python.

Uso:
    python3 chatbot.py
"""

import json
import os
import urllib.request

CIUDADES = {
    "atlacomulco": (19.7992, -99.8728, "Atlacomulco"),
    "ciudad de méxico": (19.4326, -99.1332, "Ciudad de México"),
    "cdmx": (19.4326, -99.1332, "Ciudad de México"),
    "méxico": (19.4326, -99.1332, "Ciudad de México"),
    "guadalajara": (20.6597, -103.3496, "Guadalajara"),
    "monterrey": (25.6866, -100.3161, "Monterrey"),
}


def obtener_json(url):
    """Descarga JSON de una URL y lo devuelve como dict."""
    peticion = urllib.request.Request(url, headers={"User-Agent": "chatbot-datos-mexico"})
    with urllib.request.urlopen(peticion, timeout=15) as respuesta:
        return json.loads(respuesta.read().decode("utf-8"))


def tipo_de_cambio():
    """Tipo de cambio USD -> MXN con Frankfurter API (gratuita, sin clave)."""
    try:
        datos = obtener_json("https://api.frankfurter.app/latest?from=USD&to=MXN")
        valor = datos["rates"]["MXN"]
        fecha = datos.get("date", "")
        return f"El dólar está en ${valor:.2f} pesos mexicanos ({fecha})."
    except Exception:
        return "No pude consultar el tipo de cambio en este momento. Inténtalo de nuevo."


def clima(ciudad_clave):
    """Clima actual con Open-Meteo (gratuito, sin clave)."""
    lat, lon, nombre = CIUDADES[ciudad_clave]
    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
        "&timezone=America%2FMexico_City"
    )
    try:
        datos = obtener_json(url)
        actual = datos["current"]
        return (
            f"En {nombre}: {actual['temperature_2m']}°C, "
            f"humedad {actual['relative_humidity_2m']}%, "
            f"viento {actual['wind_speed_10m']} km/h."
        )
    except Exception:
        return f"No pude consultar el clima de {nombre} en este momento."


def inflacion():
    """Nota sobre inflación: el dato oficial es del INEGI."""
    token = os.environ.get("INEGI_TOKEN")
    if not token:
        return (
            "La inflación oficial la publica el INEGI. Para consultarla en vivo, "
            "necesitas una clave de su API: ponla en la variable INEGI_TOKEN "
            "y yo la usaré en la próxima versión."
        )
    return "Tienes INEGI_TOKEN configurado, pero la consulta a la API del INEGI aún no está implementada."


def responder(pregunta):
    """Devuelve la respuesta del chatbot para una pregunta en español."""
    texto = pregunta.lower().strip()

    if texto in ("salir", "adiós", "adios", "exit", "quit"):
        return None
    if texto in ("ayuda", "help", "hola"):
        return (
            "Puedo ayudarte con:\n"
            "- Tipo de cambio: escribe 'tipo de cambio' o '¿cuánto está el dólar?'\n"
            "- Clima: escribe 'clima en Atlacomulco' o 'clima en Ciudad de México'\n"
            "- Inflación: escribe 'inflación'\n"
            "- Salir: escribe 'salir'"
        )
    if "dólar" in texto or "dolar" in texto or "tipo de cambio" in texto:
        return tipo_de_cambio()
    if "inflación" in texto or "inflacion" in texto or "inegi" in texto:
        return inflacion()
    if "clima" in texto:
        for clave in CIUDADES:
            if clave in texto:
                return clima(clave)
        return (
            "¿De qué ciudad? Por ahora conozco Atlacomulco, Ciudad de México, "
            "Guadalajara y Monterrey. Ejemplo: 'clima en Atlacomulco'."
        )
    return "No entendí eso. Escribe 'ayuda' para ver qué puedo responder."


def main():
    print("Hola, soy el chatbot de datos de México. Escribe 'ayuda' para empezar o 'salir' para terminar.")
    while True:
        try:
            pregunta = input("Tú: ")
        except (EOFError, KeyboardInterrupt):
            print("\n¡Hasta luego!")
            break
        respuesta = responder(pregunta)
        if respuesta is None:
            print("¡Hasta luego!")
            break
        print(f"Bot: {respuesta}")


if __name__ == "__main__":
    main()
