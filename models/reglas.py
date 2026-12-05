# models/reglas.py
# Reglas del negocio: validaciones y cálculos.
# No usa sqlite3 ni SQL.

TIPOS_VALIDOS = ["ingreso", "gasto"]

CATEGORIAS_VALIDAS = [
    "esenciales",
    "disfrute",
    "ahorro e inversión",
    "imprevistos",
]


def calcular_mes(fecha):
    """Devuelve el mes (YYYY-MM) a partir de una fecha (YYYY-MM-DD)."""
    return fecha[:7]


def categoria_para_guardar(tipo, categoria):
    """Devuelve la categoría que se guarda según el tipo.

    Los ingresos no llevan categoría: se descarta cualquier valor y se guarda None.
    Los gastos conservan la categoría enviada.
    """
    if tipo == "ingreso":
        return None
    if categoria is None or str(categoria).strip() == "":
        return None
    return str(categoria).strip()


def validar_movimiento(fecha, tipo, descripcion, valor, categoria):
    """Valida los datos de un movimiento antes de guardarlo.

    Retorna (es_valido, mensaje_error). Si es_valido es True,
    mensaje_error es una cadena vacía.
    """
    # Fecha no vacía
    if fecha is None or str(fecha).strip() == "":
        return False, "La fecha es obligatoria."

    # Tipo válido: ingreso o gasto
    if tipo not in TIPOS_VALIDOS:
        return False, "El tipo debe ser ingreso o gasto."

    # Valor no vacío
    if valor is None or str(valor).strip() == "":
        return False, "El valor es obligatorio."

    # Valor número entero positivo
    try:
        valor_entero = int(valor)
    except (ValueError, TypeError):
        return False, "El valor debe ser un número entero."
    if valor_entero <= 0:
        return False, "El valor debe ser un número mayor a cero."

    # Categoría según el tipo: los ingresos ignoran la categoría (se guarda None)
    if tipo == "gasto":
        if categoria is None or str(categoria).strip() == "":
            return False, "El gasto debe tener una categoría."
        if categoria not in CATEGORIAS_VALIDAS:
            return False, "La categoría no es válida."

    return True, ""
