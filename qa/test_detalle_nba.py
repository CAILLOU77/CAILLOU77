"""Comprueba en Chromium que el detalle y la gráfica cuentan los mismos partidos."""
import json
import unittest
from pathlib import Path
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright

DOCS = Path(__file__).resolve().parents[1] / "docs"
DATOS = json.loads((DOCS / "jugadores.json").read_text(encoding="utf8"))


class DetalleNBA(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pw = sync_playwright().start()
        cls.addClassCleanup(pw.stop)
        cls.browser = pw.chromium.launch()
        cls.addClassCleanup(cls.browser.close)

    def abrir(self, filas, estado=200):
        pagina = self.browser.new_page()
        self.addCleanup(pagina.close)

        def servir(ruta):
            nombre = urlsplit(ruta.request.url).path.lstrip("/")
            if nombre == "jugadores.json":
                ruta.fulfill(status=estado, json=filas)
            elif nombre in {"index.html", "tema.js", "partidos.js", "analisis.js", "detalle.js"}:
                ruta.fulfill(path=DOCS / nombre)
            else:
                ruta.abort()

        pagina.route("**/*", servir)
        pagina.goto("https://portafolio.test/index.html")
        return pagina

    def comprobar_c(self, pagina):
        lineas = pagina.locator("#detalleNBA div")
        expect(lineas).to_have_text([
            "J1 · 6 previstos → 0", "J2 · 12 previstos → 13", "J3 · 14 previstos → Pendiente"
        ])
        expect(pagina.locator("#detalleNBA strong")).to_contain_text("−2.50")
        expect(pagina.locator("#barras code").last).to_have_text("3.50 pts · 2 casos")
        pagina.check("#pendiente")
        expect(lineas.first).to_contain_text("Omitido")
        expect(pagina.locator("#detalleNBA strong")).to_contain_text("1.00")
        expect(pagina.locator("#barras code").last).to_have_text("1.00 pts · 1 caso")

    def test_duplicado_sin_cambiar_el_total(self):
        filas = DATOS.copy()
        filas[2] = filas[5]  # Se pierde el cero de C y se repite su segunda jornada.
        pagina = self.abrir(filas)
        self.comprobar_c(pagina)
        expect(pagina.locator("#detalleNBA")).to_contain_text("copia local")

    def test_orden_de_llegada_no_altera_las_jornadas(self):
        pagina = self.abrir(DATOS[::-1])
        self.comprobar_c(pagina)
        expect(pagina.locator("#detalleNBA")).not_to_contain_text("copia local")

    def test_error_http_aunque_el_json_sea_valido(self):
        pagina = self.abrir(DATOS, 503)
        self.comprobar_c(pagina)
        expect(pagina.locator("#detalleNBA")).to_contain_text("copia local")
        pagina.select_option("#jugador", "A")
        expect(pagina.locator("#detalleNBA strong")).to_contain_text("0.00")
        expect(pagina.locator("#detalleNBA")).to_contain_text("copia local")
