[![Brandon León · Python, QA y automatización](portada.svg)](https://caillou77.github.io/CAILLOU77/)

**[Abrir portafolio](https://caillou77.github.io/CAILLOU77/)** · [Probar el panel de soporte](https://caillou77.github.io/CAILLOU77/tickets.html) · [Explorar el ejemplo de SQL](https://caillou77.github.io/CAILLOU77/#analisis)

Busco mi primera oportunidad remota en QA o desarrollo con Python. Me interesa detectar errores que pasan inadvertidos en una revisión rápida, como perder un cambio de estado o confundir un cero con un dato faltante.

## Mesa de ayuda

[Aplicación de soporte](https://github.com/CAILLOU77/mesa-de-ayuda) con Python, SQLite y reportes de Excel. Si falla el registro del historial, la aplicación revierte el cambio de estado del ticket.

**Prueba rápida** · Abre la [demo con datos ficticios](https://caillou77.github.io/CAILLOU77/tickets.html), selecciona prioridad alta y estado «En curso». Deberían quedar dos tickets. Al limpiar los filtros deben volver los doce.

[11 pruebas de tickets](https://github.com/CAILLOU77/mesa-de-ayuda/blob/main/test_tickets.py) · [5 de reportes](https://github.com/CAILLOU77/mesa-de-ayuda/blob/main/test_reportes.py) · [5 de navegador](https://github.com/CAILLOU77/mesa-de-ayuda/blob/main/web/pruebas.py)

## Marcador CSV

¿Cómo distinguir un empate 0–0 de un resultado pendiente? La herramienta conserva los ceros y los identificadores, separa registros incompletos y detecta duplicados.

[Leer el caso de QA](https://github.com/CAILLOU77/CAILLOU77/blob/main/qa/marcador-csv.md) · [Ver el código](https://github.com/CAILLOU77/fanteam-player-lab/tree/main/marcador-csv) · [8 pruebas de datos](https://github.com/CAILLOU77/fanteam-player-lab/blob/main/marcador-csv/test_limpiar.py)

## Más ejemplos de código

| Área | Proyecto | Qué revisar |
| --- | --- | --- |
| APIs | [Liga MX API](https://github.com/CAILLOU77/ligamx-api) | [Pruebas de endpoints](https://github.com/CAILLOU77/ligamx-api/blob/main/tests/test_endpoints.py) de FastAPI con datos locales. |
| SQL | [FanTeam NBA](https://github.com/CAILLOU77/Fanteam-nba) | [Consulta en SQLite](https://github.com/CAILLOU77/Fanteam-nba/blob/main/evaluacion.sql) con [4 pruebas de cálculo](https://github.com/CAILLOU77/Fanteam-nba/blob/main/test_evaluacion.py). |
| Automatización | [FanTeam Player Lab](https://github.com/CAILLOU77/fanteam-player-lab) | [Script de Playwright](https://github.com/CAILLOU77/fanteam-player-lab/blob/main/scrape-fplcopilot.mjs) que convierte una tabla pública en JSON. |
| Regresión | [Survivor Liga MX Bot](https://github.com/CAILLOU77/survivor-ligamx-bot) | [Prueba de caché](https://github.com/CAILLOU77/survivor-ligamx-bot/blob/main/tests/test_cache_robustez.py) que cambia el orden de las claves de un diccionario. |
