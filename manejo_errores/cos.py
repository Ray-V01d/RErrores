"""
Coseno: cos(x')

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


def coseno_con_error(x, dx):
    """Devuelve (cos(x), error) para θ ± dθ en radianes.

    Lanza ValueError si algún dato no es finito o si dx es negativo.
    """
    validar_finitos(x=x)
    validar_incertidumbres(dx=dx)
    xy = math.cos(x)
    y_max = math.cos(x + dx)
    y_min = math.cos(x - dx)
    dxy = max(math.fabs(y_max - xy), math.fabs(y_min - xy))
    return comprobar_resultado(xy, dxy)


def main(argv=None):
    """Interfaz de línea de comandos: pide θ ± dθ e imprime cos(θ) ± error."""
    x, dx = leer_parametros(
        "COSENO = cos(x')",
        "Digite los parámetros de θ (en rad): θ ± dθ:",
        2,
        "Digite 2 números <float>",
        argv,
    )
    xy, dxy = calcular_o_salir(coseno_con_error, x, dx)
    mostrar(f"    cos(x') = {formatear_resultado(xy, dxy)}")


if __name__ == "__main__":
    main()
