# Caso de QA · Marcador CSV

[Proyecto](https://github.com/CAILLOU77/fanteam-player-lab/tree/portafolio/marcador-csv/marcador-csv) · [Datos ficticios](https://github.com/CAILLOU77/fanteam-player-lab/blob/portafolio/marcador-csv/marcador-csv/ejemplos/partidos.csv) · [Pruebas en Python](https://github.com/CAILLOU77/fanteam-player-lab/blob/portafolio/marcador-csv/marcador-csv/test_limpiar.py)

Si se rellenan las celdas vacías con ceros, un partido sin resultado puede terminar contado como empate. La regla que se prueba es conservar el valor `0` y separar cualquier registro incompleto para revisarlo.

## Resultado observado

En Python 3.12.16 pasaron las 8 pruebas de `unittest`. Al ejecutar el programa con el CSV de ejemplo, se obtuvieron estos resultados.

| Entrada | Resultado esperado | Resultado observado |
| --- | --- | --- |
| Partido 002, Montaña contra Puerto | Conservar el 0–0 | Aparece en `limpios.csv` con ambos ceros y el ID 002 |
| Partido 003, ambos goles ausentes | Separar para revisión | En `revisar.csv` con las dos celdas vacías |
| Partido 005, solo un marcador | Conservar el dato parcial | En `revisar.csv` con un gol local y el visitante vacío |
| Repeticiones de 001 y 004 | Contar cada partido una vez tras quitar espacios exteriores | Dos duplicados y una fila limpia por partido |
| Fila sin valores | Excluirla de ambas tablas | Una fila vacía en el resumen |

Las 10 filas de entrada quedan explicadas por 5 completas, 2 pendientes, 2 duplicadas y 1 vacía. Las pruebas también cubren separadores, comillas, acentos, entradas inválidas y protección contra sobrescrituras.

## Reproducir en macOS o Linux

Se necesitan Git y Python 3.9 o posterior. No se requieren paquetes externos.

```sh
git clone --single-branch --branch portafolio/marcador-csv https://github.com/CAILLOU77/fanteam-player-lab.git
cd fanteam-player-lab/marcador-csv
python3 -m unittest -v
python3 limpiar.py ejemplos/partidos.csv salida
cat salida/limpios.csv salida/revisar.csv
```

Usa un nombre de carpeta nuevo en cada ejecución. El programa rechaza una carpeta existente para proteger los resultados anteriores.

## Límite de la prueba

Una fila completa puede contener un resultado incorrecto. Si el mismo ID aparece con dos marcadores distintos, la herramienta conserva ambos. Una mejora sería generar un reporte de conflictos para que una persona contraste esos resultados con la fuente original.
