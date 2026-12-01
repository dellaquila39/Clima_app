# App del clima en Python

Un programa de consola que te dice el clima de cualquier ciudad y, además, te da recomendaciones según cómo esté el día (si llevar abrigo, paraguas, si hay mucho viento, etc.).

Lo hice como proyecto corto para practicar  la lógica con condicionales. Todavía lo sigo mejorando, abajo cuento qué viene.

## Qué hace

Le ponés un país y una ciudad, consulta la API de OpenWeatherMap y te muestra:

- La temperatura y la sensación térmica
- La humedad
- La velocidad del viento (pasada a km/h)
- La descripción del clima en español
- Recomendaciones según la temperatura, el viento y si hay lluvia o tormenta

## Ejemplo

```
¿De que pais quiere saber el clima? Escriba el codigo del pais: AR
De que ciudad quiere saber el clima: pilar
El clima en Pilar, AR es de 30.56°C con una sensacion termica de 31.91°C
con una humedad del 50% y vientos de 19.94 km/h.
Tendremos un dia de cielo claro, el clima esta calido, sal a disfrutarlo.
```

## Tecnologías

- Python 3
- `requests` para hacer las peticiones a la API
- `python-dotenv` para guardar la API key en un archivo aparte
- API de [OpenWeatherMap](https://openweathermap.org/api)

## Cómo instalarlo

1. Clonar el repositorio:

   ```
   git clone https://github.com/dellaquila39/app-clima-python.git
   cd app-clima-python
   ```

2. Instalar las librerías:

   ```
   pip install -r requirements.txt
   ```

3. Conseguir una API key gratis en [OpenWeatherMap](https://openweathermap.org/api). Ojo que las keys nuevas pueden tardar un rato en activarse, y mientras tanto la API devuelve error 401.

4. Copiar el archivo `.env.example`, renombrarlo a `.env` y poner tu key:

   ```
   OPENWEATHER_API_KEY=tu_key_aca
   ```

5. Ejecutar el programa:

   ```
   python main.py
   ```

## Qué pasa si algo sale mal

Traté de que el programa no se rompa con datos raros. Controla estos casos y avisa con un mensaje claro:

- País que no tiene 2 letras o que tiene números (se vuelve a pedir)
- Ciudad vacía (se vuelve a pedir)
- Ciudad o país que no existen
- Falta la API key en el `.env`
- No hay conexión a internet
- La API tarda demasiado en responder
- Cualquier otro código de error de la API

## Cómo funciona por dentro

Pide el código de país de 2 letras (por ejemplo AR o ES) y lo junta con la ciudad para evitar confundir ciudades que se llaman igual en distintos países. Después hace la petición, saca los datos del JSON que devuelve la API y con varios `if/elif` arma las recomendaciones. Al final junta todo en un solo mensaje, salteando las recomendaciones que no aplican.

## Decisiones de diseño

Todo el programa está en un solo archivo y sin funciones, y fue a propósito. Mi objetivo con este proyecto era practicar la lógica básica: `if/elif/else`, `while`, operadores lógicos y manejo de errores con `try/except`. Prefería ver cada paso escrito de corrido, de arriba hacia abajo.

Sé que con funciones quedaría más ordenado y más fácil de probar.

## Limitaciones conocidas

Si en un mismo país hay varias ciudades con el mismo nombre (por ejemplo, hay más de un Merlo en Argentina), la API devuelve la primera coincidencia y el programa no avisa que había otras. Es algo que descubrí probándolo y que quiero resolver.

## Próxima versión

Para la versión 2 el programa usara la API de geocodificación de OpenWeatherMap, que devuelve todas las coincidencias con su provincia. La idea es mostrarle la lista al usuario para que elija la ciudad correcta, y recién ahí pedir el clima con las coordenadas.

## Autor

Hecho por Agustin Dell Aquila, estudiante de Desarrollo de Software.