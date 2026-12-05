"""
Calcula el valor promedio, la desviación estandar y el error del valor medio de un conjunto de datos experimentales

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
)


def estadisticas(datos):
    """Devuelve (media, desviación estándar, error del valor medio) de una lista de datos.

    Lanza ValueError si hay menos de 2 datos o alguno no es finito.
    """
    datos = list(datos)
    n = len(datos)
    if n < 2:
        raise ValueError("Se necesitan al menos 2 datos")
    if not all(math.isfinite(dato) for dato in datos):
        raise ValueError("Todos los datos deben ser números finitos")
    prom = sum(datos) / n
    try:
        cua = sum((dato - prom) ** 2 for dato in datos)
    except OverflowError:
        raise ValueError("Los datos son demasiado grandes para calcular la desviación") from None
    sigma = math.sqrt(cua / (n - 1))
    error = sigma / math.sqrt(n)
    return comprobar_resultado(prom, sigma, error)


def main(argv=None):
    """Interfaz de línea de comandos: pide los datos e imprime media, σ y error."""
    datos = leer_parametros(
        "PROMEDIO = sum(d1, d2, d3, ..., dn) / n",
        "Calcula el valor medio, la desviación estándar y el error en la medida\n"
        "Introduzca los datos...",
        None,
        "Ingrese valores válidos",
        argv,
    )
    prom, sigma, error = calcular_o_salir(estadisticas, datos)
    mostrar(f"Conteo = {len(datos)}")
    mostrar(f"Media (mesurando) = {formatear_resultado(prom, error)}")
    mostrar(f"Desviación estándar = {formatear_resultado(sigma)}")


if __name__ == "__main__":
    main()
