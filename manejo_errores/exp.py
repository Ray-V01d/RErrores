"""
Exponencial: exp(x')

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


def exponencial_con_error(x, dx):
    """Devuelve (exp(x), error) para x ± dx.

    Lanza ValueError si algún dato no es finito, si dx es negativo
    o si exp(x) se desborda (x mayor que ~709).
    """
    validar_finitos(x=x)
    validar_incertidumbres(dx=dx)
    try:
        xy = math.exp(x)
    except OverflowError:
        raise ValueError("x es demasiado grande: exp(x) se desborda") from None
    dxy = xy * dx
    return comprobar_resultado(xy, dxy)


def main(argv=None):
    """Interfaz de línea de comandos: pide x ± dx e imprime exp(x) ± error."""
    x, dx = leer_parametros(
        "EXPONENCIAL = exp(x')",
        "digite los parámetros de: x ± dx",
        2,
        "Digite 2 números <float>",
        argv,
    )
    xy, dxy = calcular_o_salir(exponencial_con_error, x, dx)
    mostrar(f" exp(x') = {formatear_resultado(xy, dxy)}")


if __name__ == "__main__":
    main()
