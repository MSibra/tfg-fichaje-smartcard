"""Comprueba el código académico real sin cargar los controladores de hardware."""

import runpy
import sys
import unittest
from pathlib import Path
from types import ModuleType
from unittest.mock import Mock, patch

ARCHIVO = Path(__file__).resolve().parents[1] / "tfg" / "fabrica.py"


class DecisionOriginal(unittest.TestCase):
    def setUp(self):
        # El original hace 'from conectores import *'. Sustituimos ese módulo
        # durante la carga para que la prueba sea independiente de MySQL y PC/SC.
        doble = ModuleType("conectores")
        doble.dentroencurso = Mock()
        with patch.dict(sys.modules, {"conectores": doble}):
            fabrica = runpy.run_path(str(ARCHIVO))["fabrica"]
        self.consultar = doble.dentroencurso
        self.acceso = fabrica("DEMO-01")
        self.acceso.meter = Mock()
        self.acceso.sacar = Mock()

    def test_fuera_registra_entrada(self):
        self.consultar.return_value = 0
        self.acceso.act()
        self.consultar.assert_called_once_with("DEMO-01")
        self.acceso.meter.assert_called_once_with()
        self.acceso.sacar.assert_not_called()

    def test_dentro_registra_salida(self):
        self.consultar.return_value = 1
        self.acceso.act()
        self.consultar.assert_called_once_with("DEMO-01")
        self.acceso.sacar.assert_called_once_with()
        self.acceso.meter.assert_not_called()
