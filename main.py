import requests
import sys
import os
from dotenv import load_dotenv

load_dotenv()

app_key = os.getenv("OPENWEATHER_API_KEY")

if not app_key:
    print("No se ha encontrado la clave de la API de OpenWeather. Por favor, asegúrese de tener un archivo .env con la variable OPENWEATHER_API_KEY.")
    sys.exit(1)

pais = input("¿De que pais quiere saber el clima? Escriba el codigo del pais: ").upper().strip()

while not pais.isalpha() or len(pais) != 2:
    print("Por favor, ingrese el codigo del pais (por ejemplo, AR para Argentina o ES para España).")
    pais = input("De que pais quiere saber el clima: ").upper().strip()

ciudad = input("De que ciudad quiere saber el clima: ").strip()

while ciudad == "":
    print("Por favor, ingrese el nombre de una ciudad.")
    ciudad = input("De que ciudad quiere saber el clima?: ").strip()


url = "https://api.openweathermap.org/data/2.5/weather"

url_parametros = {
    "q": f"{ciudad},{pais}",
    "appid": app_key,
    "units": "metric",
    "lang": "es",
}

try:
    respuesta = requests.get(url, params= url_parametros, timeout=10)
except requests.exceptions.Timeout:
    print("La solicitud ha tardado demasiado tiempo en completarse. Por favor, intente nuevamente mas tarde.")
    sys.exit(1)
except requests.exceptions.ConnectionError:
    print("Error de conexion. Por favor, verifique su conexion a internet.")
    sys.exit(1)


if respuesta.status_code == 404:
    print(f"No se pudo obtener el clima de {ciudad}, {pais}. Por favor, verifique que el codigo del pais y nombre de la ciudad sean correcto.")
    sys.exit(1)
elif respuesta.status_code != 200:
    print(f"Error al obtener el clima de {ciudad}, {pais}. Codigo de estado: {respuesta.status_code}")
    sys.exit(1)

datos = respuesta.json()


sensacion_termica = datos["main"]["feels_like"]
temperatura = datos["main"]["temp"]
humedad = datos["main"]["humidity"]
viento_kmh = datos["wind"]["speed"] * 3.6
viento_kmh = round(viento_kmh, 2)
descripcion = datos["weather"][0]["description"]
ciudad_api = datos["name"]
pais_api = datos["sys"]["country"]

recomendacion_temperatura = ""

if temperatura >= 40:
    recomendacion_temperatura = "el clima esta muy caluroso, bebe mucha agua y evita estar al rayo del sol"
elif temperatura >= 20:
    recomendacion_temperatura = "el clima esta calido, sal a disfrutarlo"
elif temperatura > 10:
    recomendacion_temperatura = "el clima esta agradable, pero no te olvides de llevar un abrigo"
elif temperatura > 5:
    recomendacion_temperatura = "el clima esta fresco, no salgas sin tu campera"
else:
    recomendacion_temperatura = "el clima esta frio, no salgas, o si lo haces, abrígate bien"

recomendacion_viento = ""

if viento_kmh >= 30 and viento_kmh < 50:
    recomendacion_viento = "hay vientos moderados"
elif viento_kmh >= 50 and viento_kmh <= 60:
    recomendacion_viento = "hay vientos fuertes"
elif viento_kmh > 60 and viento_kmh <= 75:
    recomendacion_viento = "hay vientos muy fuertes, evita actividades al aire libre"
elif viento_kmh > 75:
    recomendacion_viento = "hay vientos de tormentas FUERTES, no salgas de tu casa"

main_clima = datos["weather"][0]["main"]
recomendacion_descripcion = ""

if main_clima == "Drizzle":
    recomendacion_descripcion = "Llovizna, no olvides tu paraguas"
elif main_clima == "Rain":
    recomendacion_descripcion = "Lluvias fuertes, lleva tu paraguas"
elif main_clima == "Thunderstorm":
    recomendacion_descripcion = "Tormenta, no salgas de tu casa"

descripciones_posibles = []
if recomendacion_temperatura != "":
    descripciones_posibles.append(recomendacion_temperatura)

if recomendacion_viento != "":
    descripciones_posibles.append(recomendacion_viento)

if recomendacion_descripcion != "":
    descripciones_posibles.append(recomendacion_descripcion)

print(f"El clima en {ciudad_api}, {pais_api} es de {temperatura}°C con una sensacion termica de {sensacion_termica}°C")
print(f"con una humedad del {humedad}% y vientos de {viento_kmh} km/h.")
print(f"Tendremos un dia de {descripcion}, " + ", ".join(descripciones_posibles) + ".")
