"""Simulación posterior al TFG. No usa el lector, la red ni la base de datos original."""

import argparse
import sqlite3
from contextlib import closing
from datetime import datetime

# La simulación recibe la identidad ya resuelta por un lector ficticio.
EMPLEADOS = {"DEMO-01", "DEMO-02"}
JORNADA = [
    ("DEMO-01", "2025-06-02 08:00"),
    ("DEMO-01", "2025-06-02 13:15"),
    ("DEMO-01", "2025-06-02 14:00"),
]
NOCHE = [
    ("DEMO-01", "2025-06-02 22:00"),
    ("DEMO-02", "2025-06-02 22:15"),
    ("DEMO-01", "2025-06-03 06:00"),
]


def crear_base() -> sqlite3.Connection:
    """Prepara una base efímera. Cada persona puede tener una sola estancia abierta."""
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE estancias (
            id INTEGER PRIMARY KEY,
            empleado TEXT NOT NULL,
            entrada TEXT NOT NULL,
            salida TEXT,
            CHECK (salida IS NULL OR salida > entrada)
        );
        CREATE UNIQUE INDEX una_abierta_por_empleado
            ON estancias(empleado) WHERE salida IS NULL;
    """)
    return db


def fichar(db: sqlite3.Connection, empleado: str, instante: datetime) -> tuple[str, int]:
    """Alterna entrada y salida. Las lecturas de la demo usan hora local sin zona."""
    if empleado not in EMPLEADOS:
        raise ValueError("Identificador de prueba desconocido")
    if instante.tzinfo is not None:
        raise ValueError("La simulación utiliza fechas locales sin zona horaria")
    marca = instante.isoformat(sep=" ", timespec="seconds")
    with db:
        db.execute("BEGIN IMMEDIATE")
        anterior = db.execute(
            """SELECT id, entrada, salida FROM estancias
               WHERE empleado = ? ORDER BY id DESC LIMIT 1""",
            (empleado,),
        ).fetchone()
        if anterior:
            registro, entrada, salida = anterior
            if marca <= (salida or entrada):
                raise ValueError("Lectura duplicada o fuera de orden")
            if salida is None:
                db.execute(
                    "UPDATE estancias SET salida = ? WHERE id = ? AND salida IS NULL",
                    (marca, registro),
                )
                return "SALIDA", registro
        cursor = db.execute(
            "INSERT INTO estancias (empleado, entrada) VALUES (?, ?)",
            (empleado, marca),
        )
        return "ENTRADA", cursor.lastrowid


def ejecutar(lecturas, paso=False):
    with closing(crear_base()) as db:
        print("Simulación local | SQLite en memoria | Datos ficticios")
        for empleado, fecha in lecturas:
            if paso:
                input("Pulsa Intro para leer la siguiente tarjeta... ")
            accion, registro = fichar(db, empleado, datetime.fromisoformat(fecha))
            print(f"{fecha}  {empleado}  {accion:<7}  #{registro}")

        print("\nID  Persona  Entrada           Salida")
        for registro, empleado, entrada, salida in db.execute(
            "SELECT id, empleado, entrada, salida FROM estancias ORDER BY id"
        ):
            fin = salida[:16] if salida else "abierta"
            print(f"{registro:<3} {empleado}  {entrada[:16]}  {fin}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--paso", action="store_true", help="Pausar antes de cada lectura")
    parser.add_argument("--noche", action="store_true", help="Dos personas y cambio de día")
    args = parser.parse_args()
    ejecutar(NOCHE if args.noche else JORNADA, args.paso)
