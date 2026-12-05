"""
Catálogo de operaciones: la "caja" para interfaces gráficas (PySide6) y APIs

Cada operación describe sus entradas y salidas para que una GUI pueda
construir los campos sola, y se ejecuta con calcular(clave, *valores).

    from manejo_errores.operaciones import OPERACIONES, calcular
    valor, error = calcular("suma", 5, 0.1, 3, 0.2)

Todas las operaciones lanzan ValueError con un mensaje legible ante datos
inválidos: la GUI solo necesita capturar ese error y mostrarlo.

Copyright (C) 2026 Ray
SPDX-License-Identifier: GPL-3.0-or-later
"""

from dataclasses import dataclass
from typing import Callable, Tuple

from . import (
    angulo,
    constante,
    cos,
    division,
    exp,
    gauss,
    ln,
    porcentaje,
    potencia,
    producto,
    resta,
    sin,
    suma,
    tangente,
)


@dataclass(frozen=True)
class Operacion:
    """Descripción de una operación de propagación de errores."""

    clave: str  # nombre del módulo: "suma", "sin", ...
    titulo: str  # texto para menús y botones
    formula: str  # fórmula para mostrar al usuario
    parametros: Tuple[str, ...]  # nombre de cada entrada, en orden
    resultados: Tuple[str, ...]  # nombre de cada salida, en orden
    funcion: Callable[..., Tuple[float, ...]]  # siempre devuelve una tupla
    main: Callable[..., None]  # versión de consola
    variable: bool = False  # True: acepta 2 o más datos (parametros[0] se repite)


def _como_tupla(funcion):
    """Adapta funciones que devuelven un solo número para que devuelvan una tupla."""

    def envuelta(*valores):
        resultado = funcion(*valores)
        return resultado if isinstance(resultado, tuple) else (resultado,)

    return envuelta


_VALOR_ERROR = ("valor", "error")
_X_DX = ("x", "dx")
_X_DX_Y_DY = ("x", "dx", "y", "dy")

OPERACIONES = {
    op.clave: op
    for op in (
        Operacion("angulo", "Ángulo (plano inclinado)", "θ = acos(1 - x² / 2380.5)",
                  ("x (cm)",), ("θ (grados)",), _como_tupla(angulo.calcular_angulo), angulo.main),
        Operacion("constante", "Constante por valor", "a · x'",
                  ("a", "x", "dx"), _VALOR_ERROR, constante.multiplicar_por_constante, constante.main),
        Operacion("cos", "Coseno", "cos(x')",
                  _X_DX, _VALOR_ERROR, cos.coseno_con_error, cos.main),
        Operacion("division", "División", "x' / y'",
                  _X_DX_Y_DY, _VALOR_ERROR, division.dividir_con_error, division.main),
        Operacion("exp", "Exponencial", "exp(x')",
                  _X_DX, _VALOR_ERROR, exp.exponencial_con_error, exp.main),
        Operacion("gauss", "Media, desviación y error", "sum(d1..dn) / n",
                  ("dato",), ("media", "desviación estándar", "error"),
                  lambda *datos: gauss.estadisticas(datos), gauss.main, variable=True),
        Operacion("ln", "Logaritmo natural", "ln(x')",
                  _X_DX, _VALOR_ERROR, ln.logaritmo_con_error, ln.main),
        Operacion("porcentaje", "Error relativo porcentual", "|(teo - exp) / teo| · 100",
                  ("v_teorico", "v_experimental"), ("error %",),
                  _como_tupla(porcentaje.error_relativo_porcentual), porcentaje.main),
        Operacion("potencia", "Potencia", "(x')ⁿ",
                  ("x", "dx", "n"), _VALOR_ERROR, potencia.potencia_con_error, potencia.main),
        Operacion("producto", "Producto", "x' · y'",
                  _X_DX_Y_DY, _VALOR_ERROR, producto.producto_con_error, producto.main),
        Operacion("resta", "Resta", "x' - y'",
                  _X_DX_Y_DY, _VALOR_ERROR, resta.resta_con_error, resta.main),
        Operacion("sin", "Seno", "sin(x')",
                  _X_DX, _VALOR_ERROR, sin.seno_con_error, sin.main),
        Operacion("suma", "Suma", "x' + y'",
                  _X_DX_Y_DY, _VALOR_ERROR, suma.suma_con_error, suma.main),
        Operacion("tangente", "Tangente", "tan(x')",
                  _X_DX, _VALOR_ERROR, tangente.tangente_con_error, tangente.main),
    )
}


def calcular(clave, *valores):
    """Ejecuta la operación `clave` y devuelve una tupla con sus resultados.

    Lanza ValueError si la clave no existe, si faltan o sobran valores,
    o si los datos son inválidos.
    """
    try:
        operacion = OPERACIONES[clave]
    except KeyError:
        raise ValueError(f"Operación desconocida: {clave}") from None
    if not operacion.variable and len(valores) != len(operacion.parametros):
        raise ValueError(f"{clave} necesita {len(operacion.parametros)} valores")
    return operacion.funcion(*valores)
