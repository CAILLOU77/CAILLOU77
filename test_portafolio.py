"""Pruebas de la web estática. Ejecutar con python test_portafolio.py."""
from pathlib import Path
from playwright.sync_api import expect, sync_playwright

inicio = (Path(__file__).parent / "docs" / "index.html").resolve().as_uri()
with sync_playwright() as pw:
    navegador = pw.chromium.launch()
    for ancho in (320, 360, 768, 1366):
        pagina = navegador.new_page(viewport={"width": ancho, "height": 850})
        pagina.goto(inicio)
        assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), ancho
        expect(pagina.locator("article")).to_have_count(6)
        resultado = pagina.locator("#barras code").last
        expect(resultado).to_have_text("3.50 pts · 2 casos")
        pagina.get_by_role("checkbox").check()
        expect(resultado).to_have_text("1.00 pts · 1 caso")
        pagina.get_by_role("link", name="Probar el panel").click()
        expect(pagina.get_by_role("status")).to_have_text("12 de 12 tickets")
        pagina.get_by_label("Prioridad").select_option(label="Alta")
        pagina.get_by_label("Estado", exact=True).select_option(label="En curso")
        expect(pagina.get_by_role("status")).to_have_text("2 de 12 tickets")
        pagina.get_by_role("button", name="Limpiar filtros").click()
        expect(pagina.get_by_role("status")).to_have_text("12 de 12 tickets")
        pagina.close()
        print(f"OK · {ancho} px")
    navegador.close()
