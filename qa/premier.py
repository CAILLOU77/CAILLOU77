"""Comprueba la demo publicada con el catálogo local y sin proveedores externos."""
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import expect, sync_playwright

URL = "https://survivor-ligamx.github.io/fanteam-season-lab/premier-player-lab.html?players=4700673,4700834&gw=1"
HOST = urlparse(URL).netloc


def solo_sitio(ruta):
    if urlparse(ruta.request.url).netloc == HOST:
        ruta.continue_()
    else:
        ruta.abort()


if __name__ == "__main__":
    Path("vistas").mkdir(exist_ok=True)
    with sync_playwright() as pw:
        navegador = pw.chromium.launch()
        for ancho in (390, 1280):
            pagina = navegador.new_page(viewport={"width": ancho, "height": 900})
            pagina.route("**/*", solo_sitio)
            pagina.goto(URL, wait_until="domcontentloaded")
            tarjetas = pagina.locator("#compareGrid [data-player-card]")
            expect(tarjetas).to_have_count(2, timeout=20000)
            expect(tarjetas.first).to_contain_text("Haaland")
            expect(tarjetas.last).to_contain_text("Watkins")
            expect(pagina.locator("#labGw")).to_have_value("1")
            total = pagina.locator("#resultCount").inner_text()
            pagina.locator("#labSearch").fill("Reiss Nelson")
            pagina.locator("#searchResults [data-add='4700617']").click(timeout=8000)
            expect(tarjetas).to_have_count(3)
            expect(tarjetas.last).to_contain_text("Reiss Nelson")
            pagina.locator("#compareGrid").screenshot(path=f"vistas/premier-{ancho}.png")
            print(f"{ancho}px · {total} jugadores · comparación ampliada a tres")
            pagina.close()
        navegador.close()
