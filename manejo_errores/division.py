"""
Divide dos cantidades con error

Copyright (C) 2026 Ray
SPDX-License-Identifier: GPL-3.0-or-later
"""

import math

from .comun import (
    calcular_o_salir,
    comprobar_resultado,
    formatear_resultado,
    leer_parametros,
    mostrar,
    validar_finitos,
    validar_incertidumbres,
)


def dividir_con_error(x, dx, y, dy):
    """Devuelve (x/y, error) para (x ± dx) / (y ± dy).

    Lanza ValueError si algún dato no es finito, si dx o dy son negativos,
    o si x o y son 0 (el error se calcula con errores relativos).
    """
    validar_finitos(x=x, y=y)
    validar_incertidumbres(dx=dx, dy=dy)
    if y == 0:
        raise ValueError("El divisor y no puede ser 0")
    if x == 0:
        raise ValueError("x debe ser distinto de 0 (errores relativos)")
    xy = x / y
    # |x/y| * sqrt((dx/x)² + (dy/y)²), con hypot para no desbordar
    dxy = abs(x / y) * math.hypot(dx / x, dy / y)
    return comprobar_resultado(xy, dxy)


def main(argv=None):
    """Interfaz de línea de comandos: pide x ± dx ; y ± dy e imprime el cociente."""
    x, dx, y, dy = leer_parametros(
        "DIVISIÓN = x' / y'",
        "Digite los parámetros: x ± dx ; y ± dy:",
        4,
        "Digite 4 números <float>",
        argv,
    )
    xy, dxy = calcular_o_salir(dividir_con_error, x, dx, y, dy)
    mostrar(f" x'/y' = {formatear_resultado(xy, dxy)}")


if __name__ == "__main__":
    main()
