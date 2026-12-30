# Laboratorio de QA

[Pruebas de interfaz y capturas](https://github.com/CAILLOU77/CAILLOU77/actions/workflows/portafolio.yml) · [Monitor diario](https://github.com/CAILLOU77/CAILLOU77/actions/workflows/estado.yml)

| Caso | Pasos | Resultado esperado |
| --- | --- | --- |
| [INV-01](https://github.com/CAILLOU77/inventario-bahia/blob/main/prueba_web.py) | Retirar 3 de 8 y luego intentar retirar 6 | Quedan 5. La segunda operación no aparece en Excel. |
| [CSV-01](marcador-csv.md) | Comparar 0–0 con una fila sin resultado | El empate se conserva y el partido incompleto pasa a revisión. |
| [SOP-01](../test_portafolio.py) | Alta + En curso, descargar, limpiar | El CSV contiene 4 y 10. Vuelven las 12 filas. |
| [NBA-01](recorrido.py) | Elegir C y revisar las tres jornadas | Sesgo de −2.50 con una jornada pendiente. |
| [PL-01](premier.md) | Simular un fallo del catálogo de Premier League y actualizar | Se avisa del respaldo y Reiss Nelson vuelve a aparecer tras la recuperación. |
| [WEB-01](recorrido.py) | Cambiar a Noche y abrir EN | Persiste el tema y aparece Light para regresar al modo claro. |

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
