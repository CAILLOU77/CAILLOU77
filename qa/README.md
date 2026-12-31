# Laboratorio de QA

[Pruebas de interfaz y capturas](https://github.com/CAILLOU77/CAILLOU77/actions/workflows/portafolio.yml) · [Monitor diario](https://github.com/CAILLOU77/CAILLOU77/actions/workflows/estado.yml)

| Caso | Pasos | Resultado esperado |
| --- | --- | --- |
| [INV-01](https://github.com/CAILLOU77/inventario-bahia/blob/main/prueba_web.py) | Retirar 3 de 8 y luego intentar retirar 6 | Quedan 5. La segunda operación no aparece en Excel. |
| [INV-02](https://github.com/CAILLOU77/inventario-bahia/blob/main/test_bahia.py) | Sincronizar tres conexiones que intentan retirar una unidad cada una con dos disponibles | Dos salidas de una unidad, un rechazo y saldo cero. |
| [CSV-02](https://github.com/CAILLOU77/fanteam-player-lab/blob/main/probar-tabla.mjs) | Cargar datos válidos, importar una fila con una columna de menos y recargar la página | El aviso identifica el error y se conserva la tabla anterior. |
| [CSV-01](marcador-csv.md) | Comparar 0–0 con una fila sin resultado | El empate se conserva y el partido incompleto pasa a revisión. |
| [SOP-01](../test_portafolio.py) | Alta + En curso, descargar, limpiar | El CSV contiene 4 y 10. Vuelven las 12 filas. |
| [NBA-01](recorrido.py) | Elegir C y revisar las tres jornadas | Sesgo de −2.50 con una jornada pendiente. |
| [NBA-02](test_detalle_nba.py) | Repetir la segunda jornada de C en lugar de la primera, sin cambiar el total de filas | Se avisa que se usa la copia local. El cero se conserva, con sesgo de −2.50 y error absoluto medio de 3.50. |
| [PL-01](premier.md) | Simular un fallo del catálogo de Premier League y actualizar | Se avisa del respaldo y Reiss Nelson vuelve a aparecer tras la recuperación. |
| [WEB-01](recorrido.py) | Cambiar a Noche y abrir EN | Persiste el tema y aparece Light para regresar al modo claro. |

## Nueve filas no garantizan nueve partidos

En la [demo de proyecciones](https://caillou77.github.io/CAILLOU77/#analisis), la gráfica usa una muestra local y el detalle carga un JSON. Si se repite la segunda jornada de C en lugar de la primera, el archivo sigue teniendo nueve filas y todas existen en la muestra. Antes, el detalle mostraba dos veces el mismo acierto parcial y perdía el cero: el sesgo pasaba de −2.50 a +1.00 mientras la gráfica no cambiaba.

La [prueba de regresión](test_detalle_nba.py) reproduce esa respuesta en Chromium sin tocar el archivo original. También invierte las filas y simula un HTTP 503 con JSON válido. La [validación](../docs/detalle.js) acepta cualquier orden, pero cada pareja de jugador y jornada debe coincidir exactamente una vez. Si falla la carga o la validación, el detalle avisa que está usando la misma muestra que la gráfica.

Para repetir solo este caso, instala Playwright y Chromium como se indica abajo y ejecuta `python -m unittest -v qa.test_detalle_nba`.

## Incidencia reproducida · Gráfica de Excel

**Impacto alto.** El corte no se generaba, aunque las ventas se guardaban correctamente. La prueba de reporte de Python falló en la creación de la referencia del gráfico porque la fila inicial no era un entero.

**Corrección.** [Incluir la fila de encabezados en el rango](https://github.com/CAILLOU77/inventario-bahia/commit/010308a211ee82d36d89d5be99606694a07b5ea2). El recorrido automatizado reabre el archivo para comprobar saldos y cantidades de filas.

## Repetir las comprobaciones

Con Python 3.12 desde la raíz del repositorio

```sh
python -m pip install playwright
python -m playwright install chromium
python test_portafolio.py
python qa/recorrido.py
python -m unittest discover -s qa
python qa/monitor.py
```

El último comando consulta seis rutas públicas propias, mide latencia y verifica una marca de contenido por ruta. En los datos también valida sintaxis JSON. Una ejecución con errores termina con código 1 y deja estado.json. Cada revisión es una muestra puntual. La prueba de navegador se ocupa de las interacciones y genera las capturas en vistas/.
