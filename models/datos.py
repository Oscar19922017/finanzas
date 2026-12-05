# models/datos.py
# Modelo de datos: tabla movimientos y consultas de SQLite.
# Solo este archivo usa sqlite3. La base se llama datos.db y se crea sola al arrancar si no existe.

import sqlite3
from datetime import datetime

NOMBRE_BASE_DE_DATOS = "datos.db"


def conectar():
    """Abre una conexión a la base de datos SQLite."""
    conexion = sqlite3.connect(NOMBRE_BASE_DE_DATOS)
    conexion.row_factory = sqlite3.Row
    return conexion


def inicializar_base_de_datos():
    """Crea la tabla movimientos y la base datos.db si no existen."""
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS movimientos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fecha TEXT NOT NULL,
                tipo TEXT NOT NULL,
                descripcion TEXT NOT NULL,
                valor INTEGER NOT NULL,
                categoria TEXT,
                mes TEXT NOT NULL,
                creado_en TEXT NOT NULL
            )
        """)
        conexion.commit()
    finally:
        conexion.close()


def insertar_movimiento(fecha, tipo, descripcion, valor, categoria=None):
    """Guarda un movimiento (ingreso o gasto) y devuelve su id.

    El campo mes (YYYY-MM) se deriva de la fecha. Los ingresos se guardan
    sin categoria (None).
    """
    mes = fecha[:7]  # YYYY-MM a partir de la fecha (YYYY-MM-DD)
    creado_en = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute("""
            INSERT INTO movimientos (fecha, tipo, descripcion, valor, categoria, mes, creado_en)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (fecha, tipo, descripcion, valor, categoria, mes, creado_en))
        conexion.commit()
        return cursor.lastrowid
    finally:
        conexion.close()


def listar_movimientos_por_mes(mes):
    """Devuelve los movimientos de un mes (formato YYYY-MM), ordenados por fecha e id."""
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT id, fecha, tipo, descripcion, valor, categoria, mes, creado_en
            FROM movimientos
            WHERE mes = ?
            ORDER BY fecha, id
        """, (mes,))
        return [dict(fila) for fila in cursor.fetchall()]
    finally:
        conexion.close()
