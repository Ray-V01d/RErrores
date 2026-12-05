"""
Calcula el ángulo en la fórmula del plano inclinado

Copyright (C) 2026 Ray
SPDX-License-Identifier: GPL-3.0-or-later
"""

import math

from .comun import (
    calcular_o_salir,
    formatear_resultado,
    leer_parametros,
    mostrar,
    validar_finitos,
)


def calcular_angulo(x):
    """Devuelve el ángulo en grados para el parámetro x (cm).

    Lanza ValueError si x no es finito o está fuera de [-69, 69].
    """
    validar_finitos(x=x)
    if abs(x) > 69:
        raise ValueError("x debe estar en el rango [-69, 69]")
    return math.acos(1 - x**2 / 2380.5) * 180 / math.pi


def main(argv=None):
    """Interfaz de línea de comandos: pide x (cm) e imprime el ángulo en grados."""
    (x,) = leer_parametros(
        "ÁNGULO = acos(1 - x² / 2380.5)",
        "Digite el parámetro x (cm):",
        1,
        "Digite 1 número <float> en el rango [-69, 69]",
        argv,
    )
    theta = calcular_o_salir(calcular_angulo, x)
    mostrar(f"    Ángulo = {formatear_resultado(theta)} grados")


if __name__ == "__main__":
    main()
