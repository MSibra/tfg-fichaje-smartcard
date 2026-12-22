"""Pruebas de la simulación de portafolio, separadas de las del TFG."""

import sqlite3
import unittest
from datetime import datetime

from demo import JORNADA, NOCHE, crear_base, fichar


class FichajeLocal(unittest.TestCase):
    def setUp(self):
        self.db = crear_base()
        self.addCleanup(self.db.close)

    def leer(self, evento):
        empleado, marca = evento
        return fichar(self.db, empleado, datetime.fromisoformat(marca))

    def registros(self):
        return self.db.execute(
            "SELECT empleado, entrada, salida FROM estancias ORDER BY id"
        ).fetchall()

    def test_reentrada_conserva_la_primera_estancia(self):
        acciones = [self.leer(evento) for evento in JORNADA]
        self.assertEqual(acciones, [("ENTRADA", 1), ("SALIDA", 1), ("ENTRADA", 2)])
        self.assertEqual(self.registros(), [
            ("DEMO-01", "2025-06-02 08:00:00", "2025-06-02 13:15:00"),
            ("DEMO-01", "2025-06-02 14:00:00", None),
        ])

    def test_cambio_de_dia_y_empleados_independientes(self):
        for evento in NOCHE:
            self.leer(evento)
        self.assertEqual(self.registros(), [
            ("DEMO-01", "2025-06-02 22:00:00", "2025-06-03 06:00:00"),
            ("DEMO-02", "2025-06-02 22:15:00", None),
        ])

    def test_rechaza_desconocido_sin_escribir(self):
        with self.assertRaises(ValueError):
            self.leer(("DESCONOCIDO", "2025-06-02 08:00"))
        self.assertEqual(self.registros(), [])

    def test_duplicado_no_cierra_ni_reabre(self):
        for evento in JORNADA[:2]:
            self.leer(evento)
            antes = self.registros()
            with self.assertRaises(ValueError):
                self.leer(evento)
            self.assertEqual(self.registros(), antes)

    def test_rechaza_lectura_anterior_y_recupera_transaccion(self):
        self.leer(JORNADA[1])
        with self.assertRaises(ValueError):
            self.leer(JORNADA[0])
        self.assertEqual(self.leer(JORNADA[2]), ("SALIDA", 1))

    def test_indice_impide_dos_estancias_abiertas(self):
        self.leer(JORNADA[0])
        with self.assertRaises(sqlite3.IntegrityError), self.db:
            self.db.execute(
                "INSERT INTO estancias (empleado, entrada) VALUES (?, ?)",
                ("DEMO-01", "2025-06-02 10:00:00"),
            )
        self.assertEqual(len(self.registros()), 1)
