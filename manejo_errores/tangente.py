"""
Tangente: tan(x')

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

# En coma flotante cos(π/2) vale ~6e-17, no 0: se compara con una tolerancia.
TOLERANCIA_ASINTOTA = 1e-12


def tangente_con_error(x, dx):
    """Devuelve (tan(x), error) para θ ± dθ en radianes.

    Lanza ValueError si algún dato no es finito, si dx es negativo
    o si x está en una asíntota de tan (cos(x) ≈ 0).
    """
    validar_finitos(x=x)
    validar_incertidumbres(dx=dx)
    c = math.cos(x)
    if abs(c) < TOLERANCIA_ASINTOTA:
        raise ValueError("x está en una asíntota de tan(x) (cos(x) = 0)")
    xy = math.tan(x)
    dxy = dx / c**2
    return comprobar_resultado(xy, dxy)


def main(argv=None):
    """Interfaz de línea de comandos: pide θ ± dθ e imprime tan(θ) ± error."""
    x, dx = leer_parametros(
        "TANGENTE = tan(x')",
        "Digite los parámetros de θ (en radianes): θ ± dθ",
        2,
        "Digite dos números <float>",
        argv,
    )
    xy, dxy = calcular_o_salir(tangente_con_error, x, dx)
    mostrar(f"    tan(x') = {formatear_resultado(xy, dxy)}")


if __name__ == "__main__":
    main()
