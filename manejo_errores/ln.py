"""
Logaritmo natural ln(x')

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


def logaritmo_con_error(x, dx):
    """Devuelve (ln(x), error) para x ± dx, con x > 0.

    Lanza ValueError si algún dato no es finito, si dx es negativo o si x <= 0.
    """
    validar_finitos(x=x)
    validar_incertidumbres(dx=dx)
    if x <= 0:
        raise ValueError("x debe ser mayor que 0 para ln(x)")
    logx = math.log(x)
    dlogx = dx / x
    return comprobar_resultado(logx, dlogx)


def main(argv=None):
    """Interfaz de línea de comandos: pide x ± dx e imprime ln(x) ± error."""
    x, dx = leer_parametros(
        "LOGARITMO = ln(x')",
        "Digite el parámetro: x ± dx",
        2,
        "Ingrese 2 números <float>",
        argv,
    )
    logx, dlogx = calcular_o_salir(logaritmo_con_error, x, dx)
    mostrar(f"ln(x') = {formatear_resultado(logx, dlogx)}")


if __name__ == "__main__":
    main()
