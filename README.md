# Brandon León

**Python · Pruebas de software · Calidad de datos**

Me interesa lo que pasa cuando los datos llegan incompletos, repetidos o en otro formato. Uso ejemplos de fútbol para probar esos casos y documentar cómo responde el software. Busco mi primera oportunidad remota en QA o automatización con Python.

## ¿Cómo distinguir un empate 0–0 de un resultado pendiente?

En [Marcador CSV](https://github.com/CAILLOU77/fanteam-player-lab/tree/portafolio/marcador-csv/marcador-csv), un cero cuenta como dato válido. Si falta un marcador, el partido pasa a revisión. Con 10 filas de ejemplo, la herramienta separó 5 completas, 2 por revisar, 2 duplicadas y 1 vacía.

**[Ver el caso de QA y sus 8 pruebas](https://github.com/CAILLOU77/CAILLOU77/blob/main/qa/marcador-csv.md)** · [Leer el código](https://github.com/CAILLOU77/fanteam-player-lab/blob/portafolio/marcador-csv/marcador-csv/limpiar.py)

## Otros proyectos

| Proyecto | Qué puedes revisar |
| --- | --- |
| [Liga MX API](https://github.com/CAILLOU77/ligamx-api) | API REST con FastAPI. Las [pruebas de endpoints](https://github.com/CAILLOU77/ligamx-api/blob/main/tests/test_endpoints.py) usan datos de prueba para consultar la API sin depender de la red. |
| [Survivor Liga MX Bot](https://github.com/CAILLOU77/survivor-ligamx-bot) | Análisis de partidos en Python. Una [prueba de regresión](https://github.com/CAILLOU77/survivor-ligamx-bot/blob/main/tests/test_cache_robustez.py) comprueba qué ocurre al cambiar el orden de las claves de un diccionario en una consulta con caché. |
| [FanTeam Player Lab](https://github.com/CAILLOU77/fanteam-player-lab) | Tabla para comparar proyecciones de jugadores. Incluye un [script con Playwright](https://github.com/CAILLOU77/fanteam-player-lab/blob/main/scrape-fplcopilot.mjs) que lee una tabla pública y guarda los datos en JSON. |
