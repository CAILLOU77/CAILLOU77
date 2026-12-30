"""Pruebas de la web estática. Ejecutar con python test_portafolio.py."""
import csv
from pathlib import Path
from playwright.sync_api import expect, sync_playwright

inicio = (Path(__file__).parent / "docs" / "index.html").resolve().as_uri()
with sync_playwright() as pw:
    navegador = pw.chromium.launch()
    for ancho in (320, 360, 768, 1366):
        pagina = navegador.new_page(viewport={"width": ancho, "height": 850})
        pagina.goto(inicio)
        assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), ancho
        expect(pagina.locator("article")).to_have_count(8)
        pagina.locator('[data-skill="qa"]').click()
        expect(pagina.locator('article:visible')).to_have_count(4)
        expect(pagina.locator('#premier')).to_be_visible()
        pagina.locator('[data-skill="all"]').click()
        expect(pagina.locator('article:visible')).to_have_count(8)
        expect(pagina.locator("#premier > a")).to_have_attribute(
            "href", "https://survivor-ligamx.github.io/fanteam-season-lab/premier-player-lab.html?players=4700673,4700834&gw=1"
        )
        expect(pagina.get_by_role("heading", level=1)).to_be_visible()
        assert pagina.locator("h1 img").evaluate("foto => foto.naturalWidth > 0")
        for paso, opcion in enumerate(("Conservar", "Revisar", "Duplicada", "Revisar"), 1):
            expect(pagina.locator("#paso")).to_have_text(f"{paso} / 4")
            pagina.get_by_role("button", name=opcion, exact=True).click()
            expect(pagina.locator("#respuesta")).to_contain_text("Correcto.")
            assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), ancho
            pagina.locator("#siguiente").click()
        expect(pagina.locator("#paso")).to_have_text("1 / 4")
        expect(pagina.locator("#siguiente")).to_be_disabled()
        resultado = pagina.locator("#barras code").last
        expect(resultado).to_have_text("3.50 pts · 2 casos")
        pagina.get_by_role("checkbox").check()
        expect(resultado).to_have_text("1.00 pts · 1 caso")
        pagina.get_by_role("link", name="Probar el panel").click()
        expect(pagina.get_by_role("status")).to_have_text("12 de 12 tickets")
        pagina.get_by_label("Prioridad").select_option(label="Alta")
        pagina.get_by_label("Estado", exact=True).select_option(label="En curso")
        expect(pagina.get_by_role("status")).to_have_text("2 de 12 tickets")
        with pagina.expect_download() as descarga:
            pagina.get_by_role("button", name="Descargar selección CSV").click()
        with descarga.value.path().open(encoding="utf-8-sig", newline="") as archivo:
            assert [fila["ID"] for fila in csv.DictReader(archivo)] == ["4", "10"]
        pagina.get_by_role("button", name="Limpiar filtros").click()
        expect(pagina.get_by_role("status")).to_have_text("12 de 12 tickets")
        assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), ancho
        pagina.close()
        print(f"OK · {ancho} px")
    navegador.close()
