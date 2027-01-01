# Brandon León | Python Developer · QA Automation · Data Quality

[![Portafolio de Brandon León](docs/costa.svg)](https://caillou77.github.io/CAILLOU77/)

Busco mi primera oportunidad remota en **desarrollo con Python, automatización de pruebas o calidad de datos**. Trabajo con Python, FastAPI, SQL y Playwright. En mis proyectos compruebo que lo que muestra la pantalla coincida con lo que se guarda y se exporta.

[Portafolio interactivo](https://caillou77.github.io/CAILLOU77/) · [Laboratorio de QA](qa/README.md) · [English](https://caillou77.github.io/CAILLOU77/en.html)

[![Pruebas del portafolio en Chromium](https://github.com/CAILLOU77/CAILLOU77/actions/workflows/portafolio.yml/badge.svg?branch=main)](https://github.com/CAILLOU77/CAILLOU77/actions/workflows/portafolio.yml)

## Proyecto destacado · [Liga MX API](https://github.com/CAILLOU77/ligamx-api)

[![Pruebas de la API](https://github.com/CAILLOU77/ligamx-api/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/CAILLOU77/ligamx-api/actions/workflows/tests.yml) [![Integridad de la sincronización en PostgreSQL](https://github.com/CAILLOU77/ligamx-api/actions/workflows/postgres.yml/badge.svg?branch=main)](https://github.com/CAILLOU77/ligamx-api/actions/workflows/postgres.yml) [![Pruebas sin conexión](https://github.com/CAILLOU77/ligamx-api/actions/workflows/sintetico.yml/badge.svg?branch=main)](https://github.com/CAILLOU77/ligamx-api/actions/workflows/sintetico.yml) [![Instalación en Linux, macOS y Windows](https://github.com/CAILLOU77/ligamx-api/actions/workflows/instalacion.yml/badge.svg?branch=main)](https://github.com/CAILLOU77/ligamx-api/actions/workflows/instalacion.yml) [![Verificación de la guía rápida](https://github.com/CAILLOU77/ligamx-api/actions/workflows/guia.yml/badge.svg?branch=main)](https://github.com/CAILLOU77/ligamx-api/actions/workflows/guia.yml)

Soy el mantenedor principal de esta API de fútbol mexicano. Con Python y FastAPI reúne resultados, clasificaciones y estadísticas. Incluye una [demo con datos ficticios](https://github.com/CAILLOU77/ligamx-api/blob/v1.0.0/docs/MODO_SINTETICO.md) que funciona sin claves y sin conexión después de instalar las dependencias.

**¿Cómo se distingue un empate 0–0 de un partido pendiente?** En el [caso de prueba con SQL](https://github.com/CAILLOU77/ligamx-api/blob/v1.0.0/docs/etapa-3/SQL-Y-SURVIVOR.md), una consulta independiente permite comprobar que el empate suma un punto a cada equipo y el partido pendiente queda fuera de la tabla.

### [Versión 1.0.0](https://github.com/CAILLOU77/ligamx-api/releases/tag/v1.0.0) · Resultados en GitHub Actions

- [**612 pruebas aprobadas y 87.13 % de cobertura**](https://github.com/CAILLOU77/ligamx-api/actions/runs/53078218112) en el flujo principal, con 25 pruebas omitidas. [PostgreSQL se valida por separado](https://github.com/CAILLOU77/ligamx-api/actions/runs/53078218075).
- [Instalación verificada en Linux, macOS y Windows](https://github.com/CAILLOU77/ligamx-api/actions/runs/53078218136) y [pruebas sin conexión en Linux](https://github.com/CAILLOU77/ligamx-api/actions/runs/53078218096).

## Mesa de ayuda · Prueba desde el navegador

[![Pruebas de la mesa de ayuda en Python y Chromium](https://github.com/CAILLOU77/mesa-de-ayuda/actions/workflows/pruebas.yml/badge.svg?branch=main)](https://github.com/CAILLOU77/mesa-de-ayuda/actions/workflows/pruebas.yml)

Abre la [mesa de ayuda](https://caillou77.github.io/CAILLOU77/tickets.html), elige **Alta** y **En curso** y descarga la selección. El CSV debe contener solo los tickets **4 y 10**. [Ver la prueba automatizada](https://github.com/CAILLOU77/mesa-de-ayuda/blob/main/web/pruebas.py).

### Del fallo a la prueba de regresión

En la mesa de ayuda, una búsqueda sin coincidencias dejaba la tabla vacía incluso al limpiar los filtros. El resultado esperado era recuperar los doce tickets.

El panel calculaba las filas antes de restablecer el formulario. Aquí están el [fallo en Chromium](https://github.com/CAILLOU77/mesa-de-ayuda/actions/runs/52451622393), la [corrección](https://github.com/CAILLOU77/mesa-de-ayuda/commit/2e469862b78f2f5ce0cf0a3acd1f46d20cf66847) y las [pruebas de navegador](https://github.com/CAILLOU77/mesa-de-ayuda/blob/main/web/pruebas.py).

## Otros tres casos para explorar

| Si te interesa… | Prueba esto | Evidencia |
| :--- | :--- | :--- |
| **Pruebas web** | [Compara dos delanteros de la Premier](https://survivor-ligamx.github.io/fanteam-season-lab/premier-player-lab.html?players=4700673,4700834&gw=1) y busca a Reiss Nelson. | [Cómo detectar que faltan 578 jugadores aunque la página cargue](qa/premier.md) |
| **Integridad de datos** | [Inventario Bahía](https://caillou77.github.io/CAILLOU77/bahia/): intenta retirar más bolsas de las disponibles. | [Dos ventas simultáneas y una sola unidad](https://github.com/CAILLOU77/inventario-bahia/blob/main/test_bahia.py) |
| **Validación de archivos** | [Player Lab](https://github.com/CAILLOU77/fanteam-player-lab#reproducir-los-casos-de-importación) · Intenta importar una fila a la que le falta una columna. La tabla anterior debe seguir disponible. | [Pruebas de importación y persistencia](https://github.com/CAILLOU77/fanteam-player-lab/blob/main/probar-tabla.mjs) |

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

[Pull Shark](https://github.com/CAILLOU77?achievement=pull-shark&tab=achievements) · [Solicitud integrada](https://github.com/CAILLOU77/survivor-ligamx-bot/pull/26)

[Pair Extraordinaire](https://github.com/CAILLOU77?achievement=pair-extraordinaire&tab=achievements) · [Contribución en coautoría con Kiro](https://github.com/CAILLOU77/survivor-ligamx-bot/pull/7), un asistente de programación.

[Ver todos mis logros y niveles en GitHub](https://github.com/CAILLOU77?tab=achievements)

</details>
