# Brandon León · QA y desarrollo con Python

[![Portafolio de Brandon León](docs/costa.svg)](https://caillou77.github.io/CAILLOU77/)

Busco mi primera oportunidad remota en **QA, calidad de datos o desarrollo con Python**. Trabajo con Python, SQL y Playwright. Pruebo que los datos que ves en pantalla coincidan con los que se guardan y se exportan.

**Prueba rápida en el navegador.** Abre la [mesa de ayuda](https://caillou77.github.io/CAILLOU77/tickets.html), elige **Alta** y **En curso** y descarga la selección. El CSV debe contener solo los tickets **4 y 10**. [Ver la prueba automatizada](https://github.com/CAILLOU77/mesa-de-ayuda/blob/main/web/pruebas.py).

[Portafolio interactivo](https://caillou77.github.io/CAILLOU77/) · [Laboratorio de QA](qa/README.md) · [Pruebas de la web](https://github.com/CAILLOU77/CAILLOU77/actions/workflows/portafolio.yml) · [English](https://caillou77.github.io/CAILLOU77/en.html)

## Otros tres casos para explorar

| Si te interesa… | Prueba esto | Evidencia |
| :--- | :--- | :--- |
| **Pruebas web** | [Compara dos delanteros de la Premier](https://survivor-ligamx.github.io/fanteam-season-lab/premier-player-lab.html?players=4700673,4700834&gw=1) y busca a Reiss Nelson. | [Cómo detectar que faltan 578 jugadores aunque la página cargue](qa/premier.md) |
| **Integridad de datos** | [Inventario Bahía](https://caillou77.github.io/CAILLOU77/bahia/): intenta retirar más bolsas de las disponibles. | [Dos ventas simultáneas y una sola unidad](https://github.com/CAILLOU77/inventario-bahia/blob/main/test_bahia.py) |
| **Validación de archivos** | [Player Lab](https://github.com/CAILLOU77/fanteam-player-lab#reproducir-los-casos-de-importación) · Intenta importar una fila a la que le falta una columna. La tabla anterior debe seguir disponible. | [Pruebas de importación y persistencia](https://github.com/CAILLOU77/fanteam-player-lab/blob/main/probar-tabla.mjs) |

### Del fallo a la prueba de regresión

En la mesa de ayuda, una búsqueda sin coincidencias dejaba la tabla vacía incluso al limpiar los filtros. El resultado esperado era recuperar los doce tickets.

El panel calculaba las filas antes de restablecer el formulario. Aquí están el [fallo en Chromium](https://github.com/CAILLOU77/mesa-de-ayuda/actions/runs/52451622393), la [corrección](https://github.com/CAILLOU77/mesa-de-ayuda/commit/2e469862b78f2f5ce0cf0a3acd1f46d20cf66847) y las [pruebas de navegador](https://github.com/CAILLOU77/mesa-de-ayuda/blob/main/web/pruebas.py).

## Dos ejercicios de calidad de datos

| Demo | Qué comprobar | Código y pruebas |
| --- | --- | --- |
| [Marcador CSV](https://caillou77.github.io/CAILLOU77/#marcador) | Conserva el 0–0 y separa el partido que no tiene resultado. | [Limpieza en Python](https://github.com/CAILLOU77/fanteam-player-lab/tree/main/marcador-csv) · [Caso de QA](qa/marcador-csv.md) |
| [FanTeam NBA](https://caillou77.github.io/CAILLOU77/#analisis) | Omite el cero de C: el error medio baja de 3.50 a 1 sin mejorar la proyección. | [Consulta SQL](https://github.com/CAILLOU77/Fanteam-nba/blob/main/evaluacion.sql) · [Casos límite](https://github.com/CAILLOU77/Fanteam-nba/blob/main/test_evaluacion.py) |

## Del dato al diagnóstico

- **[Liga MX API](https://github.com/CAILLOU77/ligamx-api)** · Cómo probar respuestas 200 y 404 con datos locales y [calcular la edad antes y después de un cumpleaños](https://github.com/CAILLOU77/ligamx-api/pull/12).
- **[Survivor Liga MX](https://github.com/CAILLOU77/survivor-ligamx-bot)** · [La prueba de caché](https://github.com/CAILLOU77/survivor-ligamx-bot/blob/main/tests/test_cache_robustez.py) comprueba que reordenar las claves de un diccionario no repita un cálculo.
- **[Player Lab](https://github.com/CAILLOU77/fanteam-player-lab)** · [De una tabla web a JSON con Playwright](https://github.com/CAILLOU77/fanteam-player-lab/blob/main/scrape-fplcopilot.mjs), sin mezclar sistemas de puntuación distintos.
- **[Premier League](https://github.com/survivor-ligamx/fanteam-season-lab)** · [Pruebas del catálogo y su recuperación](https://github.com/survivor-ligamx/fanteam-season-lab/blob/main/test/e2e/premier.spec.mjs) con Playwright.

<details>
<summary>Colaboración en GitHub</summary>

[Pull Shark ×2](https://github.com/CAILLOU77?achievement=pull-shark&tab=achievements) · [Solicitud integrada](https://github.com/CAILLOU77/survivor-ligamx-bot/pull/26)

[Pair Extraordinaire](https://github.com/CAILLOU77?achievement=pair-extraordinaire&tab=achievements) · [Contribución en coautoría con Kiro](https://github.com/CAILLOU77/survivor-ligamx-bot/pull/7), un asistente de programación.

</details>
