"""
Multiplica un valor con error por una constante: a * x'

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


def multiplicar_por_constante(a, x, dx):
    """Devuelve (resultado, error) de a * (x ± dx).

    Lanza ValueError si algún dato no es finito o si dx es negativo.
    """
    validar_finitos(a=a, x=x)
    validar_incertidumbres(dx=dx)
    return comprobar_resultado(a * x, math.fabs(a * dx))


def main(argv=None):
    """Interfaz de línea de comandos: pide a, x, dx e imprime el resultado."""
    a, x, dx = leer_parametros(
        "CONSTANTE = a * x'",
        "Digite los parámetros: a ; x ± dx:",
        3,
        "Digite 3 números <float>",
        argv,
    )
    xy, dxy = calcular_o_salir(multiplicar_por_constante, a, x, dx)
    mostrar(f"    a * x' = {formatear_resultado(xy, dxy)}")


if __name__ == "__main__":
    main()
