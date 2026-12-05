"""
Calcula una cantidad con error elevada a una constante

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


def potencia_con_error(x, dx, n):
    """Devuelve (x**n, error) para (x ± dx)**n.

    Lanza ValueError si algún dato no es finito, si dx es negativo,
    si x = 0 con n < 1 (derivada indefinida), si x < 0 con n no entero
    (resultado complejo) o si el resultado se desborda.
    """
    validar_finitos(x=x, n=n)
    validar_incertidumbres(dx=dx)
    if x == 0 and n < 1:
        raise ValueError("x no puede ser 0 con n < 1 (derivada indefinida)")
    if x < 0 and n != math.floor(n):
        raise ValueError("x no puede ser negativo con n no entero (resultado complejo)")
    try:
        xy = math.pow(x, n)
        dxy = abs(n * math.pow(x, n - 1)) * dx
    except OverflowError:
        raise ValueError("El resultado se sale del rango numérico") from None
    return comprobar_resultado(xy, dxy)


def main(argv=None):
    """Interfaz de línea de comandos: pide x ± dx ; n e imprime (x')ⁿ ± error."""
    x, dx, n = leer_parametros(
        "POTENCIA = (x')ⁿ",
        "Digite los parámetros: x ± dx ; n",
        3,
        "Digite 3 números <float>",
        argv,
    )
    xy, dxy = calcular_o_salir(potencia_con_error, x, dx, n)
    mostrar(f"    (x')ⁿ = {formatear_resultado(xy, dxy)}")


if __name__ == "__main__":
    main()
