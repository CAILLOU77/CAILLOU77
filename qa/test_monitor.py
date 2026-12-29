import unittest
from io import BytesIO
from unittest.mock import Mock

from monitor import medir


class TestMonitor(unittest.TestCase):
    def simular(self, cuerpo, codigo=200):
        pagina = BytesIO(cuerpo)
        pagina.status = codigo
        return medir("datos.json", "sku", Mock(return_value=pagina))

    def test_datos_validos(self):
        self.assertTrue(self.simular(b'{"sku":"A"}')["ok"])

    def test_pagina_equivocada(self):
        self.assertFalse(self.simular(b'{"mensaje":"sin datos"}')["ok"])

    def test_json_cortado(self):
        self.assertFalse(self.simular(b'{"sku":')["ok"])

    def test_timeout(self):
        self.assertFalse(medir("", "titulo", Mock(side_effect=TimeoutError()))["ok"])

    def test_estado(self):
        self.assertFalse(self.simular(b'{"sku":"A"}', 503)["ok"])
