"""
Resta dos valores con error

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


def resta_con_error(x, dx, y, dy):
    """Devuelve (x - y, error) para (x ± dx) - (y ± dy).

    Lanza ValueError si algún dato no es finito o si dx o dy son negativos.
    """
    validar_finitos(x=x, y=y)
    validar_incertidumbres(dx=dx, dy=dy)
    xy = x - y
    dxy = math.hypot(dx, dy)  # sqrt(dx² + dy²), sin desbordar
    return comprobar_resultado(xy, dxy)


def main(argv=None):
    """Interfaz de línea de comandos: pide x ± dx ; y ± dy e imprime la resta."""
    x, dx, y, dy = leer_parametros(
        "RESTA = x' - y'",
        "Digite los parámetros: x ± dx ; y ± dy",
        4,
        "Digite 4 números <float>",
        argv,
    )
    xy, dxy = calcular_o_salir(resta_con_error, x, dx, y, dy)
    mostrar(f"    x' - y' = {formatear_resultado(xy, dxy)}")


if __name__ == "__main__":
    main()
