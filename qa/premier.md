# Premier League · Cuando una página abre pero le faltan jugadores

[Comparar a Haaland y Watkins](https://survivor-ligamx.github.io/fanteam-season-lab/premier-player-lab.html?players=4700673,4700834&gw=1) · [Ver la corrección](https://github.com/survivor-ligamx/fanteam-season-lab/commit/2ecdf36a5c940d21a8b6a565c2ad54cb157475e1) · [Pruebas de navegador](https://github.com/survivor-ligamx/fanteam-season-lab/blob/main/test/e2e/premier.spec.mjs)

**PL-01 · Búsqueda incompleta.** Los dos delanteros aparecían incluso si fallaba la carga del catálogo. Ambos estaban entre los 31 jugadores de respaldo. Una prueba que solo abriera el enlace y comprobara sus nombres habría pasado.

La diferencia se ve al buscar **Reiss Nelson**. Está en el catálogo de agosto de 2026 y falta en la copia de emergencia. El comparador buscaba los datos en `index.html`, aunque ya se habían movido a `src/app/data.js`. La respuesta HTTP seguía siendo 200.

## Cómo comprobarlo

| Acción | Qué debe ocurrir |
| --- | --- |
| Abrir la comparación de la jornada 1 | Aparecen Haaland y Watkins. |
| Escribir Reiss Nelson en el buscador | Aparece una opción para agregarlo. |
| Interrumpir la petición del catálogo y recargar | La interfaz avisa que muestra el catálogo de respaldo. |
| Restablecer la conexión y pulsar Actualizar | Desaparece el aviso y vuelve a encontrarse a Nelson. |

La [prueba en Chromium](https://github.com/survivor-ligamx/fanteam-season-lab/blob/main/test/e2e/premier.spec.mjs) provoca una respuesta 503 solo en la primera petición. La [prueba en Node](https://github.com/survivor-ligamx/fanteam-season-lab/blob/main/test/frontend/premier-catalog.test.mjs) cubre otro caso, recibir HTML en lugar de datos.

## Por qué también se revisan los identificadores

El catálogo creció de 580 a 609 jugadores. Cambiar el número esperado habría dejado un hueco. Si se pierde una fila y aparece otra en su lugar, el total sigue siendo correcto. El [validador](https://github.com/survivor-ligamx/fanteam-season-lab/blob/main/scripts/validate-catalog.mjs) señala tanto el identificador ausente como el inesperado.

Las proyecciones de muestra corresponden a julio de 2026. Estas pruebas verifican la integridad de los datos y la recuperación ante fallos. La precisión deportiva requiere comparar los pronósticos con resultados reales.

## Prueba sobre la página publicada

Con Playwright y Chromium instalados, `python qa/premier.py` abre el enlace en dos anchos, añade a Nelson y guarda las capturas en `vistas/`. Solo se permiten peticiones al sitio publicado para separar el funcionamiento del catálogo de la disponibilidad de terceros.
