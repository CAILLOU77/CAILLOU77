"""Comprueba las vistas servidas por HTTP, incluidas las que cargan JSON."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright, expect

Path("vistas").mkdir(exist_ok=True)
with ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory="docs")) as servidor:
    Thread(target=servidor.serve_forever, daemon=True).start()
    inicio = f"http://127.0.0.1:{servidor.server_port}/"
    with sync_playwright() as pw:
        navegador = pw.chromium.launch()
        for ancho in (320, 390, 768, 1280):
            p = navegador.new_page(viewport={"width": ancho, "height": 900}, color_scheme="light")
            p.goto(inicio)
            p.click("#tema")
            p.click("a[lang=en]")
            expect(p.locator("#tema")).to_have_text("Light")
            for ruta in ("en.html", "", "tickets.html", "bahia/"):
                p.goto(inicio + ruta)
                if not ruta:
                    p.select_option("#jugador", "C")
                    expect(p.locator("#detalleNBA")).to_contain_text("Pendiente")
                    expect(p.locator("#detalleNBA")).to_contain_text("−2.50")
                if ruta == "bahia/":
                    p.click("#mov button")
                    expect(p.locator("#aviso")).to_contain_text("Saldo: 5")
                assert p.evaluate("document.documentElement.scrollWidth <= innerWidth"), (ancho, ruta)
                if ancho in (390,1280):
                    nombre = ruta.strip("/") or "inicio"
                    p.screenshot(path=f"vistas/{nombre}-{ancho}.jpg", full_page=True, quality=82)
            p.close()
        navegador.close()
    servidor.shutdown()
