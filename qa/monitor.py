"""Verifica las páginas de mi portafolio y guarda una medición por ruta."""
import json
import time
from datetime import datetime, timezone
from urllib.request import urlopen

BASE = "https://caillou77.github.io/CAILLOU77/"
RUTAS = {
    "": 'id="bahia"',
    "tickets.html": 'id="exportar"',
    "en.html": "Selected projects",
    "bahia/": 'id="mov"',
    "bahia/ejemplo.json": "CAF-01",
    "jugadores.json": "proyeccion",
}


def medir(ruta, marca, abrir=urlopen):
    inicio = time.monotonic()
    dato = dict(ruta=ruta or "/", fecha=datetime.now(timezone.utc).isoformat(), ok=False)
    try:
        with abrir(BASE + ruta, timeout=10) as r:
            dato["http"] = r.status
            texto = r.read(500000).decode("utf8")
            if ruta.endswith(".json"):
                json.loads(texto)
            dato["ok"] = r.status == 200 and marca in texto
            if not dato["ok"]:
                dato["error"] = "Revisar estado HTTP o contenido"
    except (OSError, ValueError) as error:
        dato["error"] = str(error)
    dato["ms"] = round((time.monotonic() - inicio) * 1000)
    return dato


if __name__ == "__main__":
    resultados = [medir(ruta, marca) for ruta, marca in RUTAS.items()]
    with open("estado.json", "w", encoding="utf8") as f:
        json.dump(resultados, f, indent=2)
    for resultado in resultados:
        print(resultado)
    raise SystemExit(int(not all(r["ok"] for r in resultados)))
