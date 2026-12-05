"""
Seno: sin(x')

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


def seno_con_error(x, dx):
    """Devuelve (sin(x), error) para θ ± dθ en radianes.

    Lanza ValueError si algún dato no es finito o si dx es negativo.
    """
    validar_finitos(x=x)
    validar_incertidumbres(dx=dx)
    xy = math.sin(x)
    dxy = abs(math.cos(x)) * dx
    return comprobar_resultado(xy, dxy)


def main(argv=None):
    """Interfaz de línea de comandos: pide θ ± dθ e imprime sin(θ) ± error."""
    x, dx = leer_parametros(
        "SENO = sin(x')",
        "Digite los parámetros de θ (en radianes): θ ± dθ",
        2,
        "Digite dos números <float>",
        argv,
    )
    xy, dxy = calcular_o_salir(seno_con_error, x, dx)
    mostrar(f"    sin(x') = {formatear_resultado(xy, dxy)}")


if __name__ == "__main__":
    main()
