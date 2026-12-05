"""
Multiplica dos valores con error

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


def producto_con_error(x, dx, y, dy):
    """Devuelve (x*y, error) para (x ± dx) * (y ± dy).

    Lanza ValueError si algún dato no es finito, si dx o dy son negativos
    o si x o y son 0 (el error se calcula con errores relativos).
    """
    validar_finitos(x=x, y=y)
    validar_incertidumbres(dx=dx, dy=dy)
    if x == 0 or y == 0:
        raise ValueError("x e y deben ser distintos de 0 (errores relativos)")
    xy = x * y
    # |x*y| * sqrt((dx/x)² + (dy/y)²), con hypot para no desbordar
    dxy = abs(xy) * math.hypot(dx / x, dy / y)
    return comprobar_resultado(xy, dxy)


def main(argv=None):
    """Interfaz de línea de comandos: pide x ± dx ; y ± dy e imprime el producto."""
    x, dx, y, dy = leer_parametros(
        "PRODUCTO = x' * y'",
        "Digite los parámetros: x ± dx ; y ± dy",
        4,
        "Digite 4 números <float>",
        argv,
    )
    xy, dxy = calcular_o_salir(producto_con_error, x, dx, y, dy)
    mostrar(f"    x'*y' = {formatear_resultado(xy, dxy)}")


if __name__ == "__main__":
    main()
