"""
Calcula el error relativo porcentual del valor teórico respecto al valor experimental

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
)


def error_relativo_porcentual(teo, exp):
    """Devuelve |(teo - exp) / teo| * 100, con teo != 0.

    Lanza ValueError si algún dato no es finito o si teo es 0.
    """
    validar_finitos(teo=teo, exp=exp)
    if teo == 0:
        raise ValueError("v_teorico no puede ser 0")
    resultado = math.fabs((teo - exp) / teo) * 100
    comprobar_resultado(resultado)
    return resultado


def main(argv=None):
    """Interfaz de línea de comandos: pide v_teorico y v_experimental e imprime el error %."""
    teo, exp = leer_parametros(
        "PORCENTAJE = |(teo - exp) / teo| * 100",
        "Digite los parámetros: v_teorico ; v_experimental",
        2,
        "Digite dos números <float>",
        argv,
    )
    error = calcular_o_salir(error_relativo_porcentual, teo, exp)
    mostrar(f"Err% = {formatear_resultado(error)} %")


if __name__ == "__main__":
    main()
