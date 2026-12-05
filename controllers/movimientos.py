# controllers/movimientos.py
# Controlador de movimientos: formulario, guardar y listado del mes.

from flask import Blueprint, request, render_template, redirect, url_for
from models.reglas import validar_movimiento, calcular_mes, categoria_para_guardar
from models.datos import insertar_movimiento, listar_movimientos_por_mes

movimientos_bp = Blueprint("movimientos", __name__)


@movimientos_bp.route("/nuevo-movimiento", methods=["GET"])
def nuevo_movimiento():
    """Muestra el formulario para registrar un ingreso o un gasto."""
    return render_template("nuevo_movimiento.html")


@movimientos_bp.route("/nuevo-movimiento", methods=["POST"])
def guardar_movimiento():
    """Guarda un movimiento si los datos son válidos."""
    fecha = request.form.get("fecha", "").strip()
    tipo = request.form.get("tipo", "").strip()
    descripcion = request.form.get("descripcion", "").strip()
    valor = request.form.get("valor", "").strip()
    categoria = request.form.get("categoria", "").strip() or None

    es_valido, mensaje = validar_movimiento(fecha, tipo, descripcion, valor, categoria)

    if not es_valido:
        return render_template(
            "nuevo_movimiento.html",
            error=mensaje,
            fecha=fecha,
            tipo=tipo,
            descripcion=descripcion,
            valor=valor,
            categoria=categoria,
        )

    valor_entero = int(valor)
    categoria_guardar = categoria_para_guardar(tipo, categoria)
    insertar_movimiento(fecha, tipo, descripcion, valor_entero, categoria_guardar)

    mes = calcular_mes(fecha)
    return redirect(url_for("movimientos.listar_movimientos", mes=mes))


@movimientos_bp.route("/movimientos/<mes>", methods=["GET"])
def listar_movimientos(mes):
    """Lista los movimientos de un mes (formato YYYY-MM)."""
    movimientos = listar_movimientos_por_mes(mes)
    return render_template("lista_movimientos.html", mes=mes, movimientos=movimientos)
