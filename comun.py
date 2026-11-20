"""
Utilidades compartidas por los programas de manejo de errores

Validación de datos, lectura de parámetros (por argumentos de línea de
comandos o por teclado) y salida ordenada de errores.

Copyright (C) 2026 Ray
SPDX-License-Identifier: GPL-3.0-or-later
"""

import math
import re
import sys

_SEPARADORES = re.compile(r"[\s;±]+")


def validar_finitos(**valores):
    """Lanza ValueError si algún valor es NaN o infinito."""
    for nombre, valor in valores.items():
        if not math.isfinite(valor):
            raise ValueError(f"{nombre} debe ser un número finito")


def validar_incertidumbres(**valores):
    """Lanza ValueError si alguna incertidumbre no es finita o es negativa."""
    validar_finitos(**valores)
    for nombre, valor in valores.items():
        if valor < 0:
            raise ValueError(f"{nombre} no puede ser negativo")


def comprobar_resultado(*valores):
    """Devuelve los valores como tupla; ValueError si alguno es NaN o infinito."""
    if not all(math.isfinite(valor) for valor in valores):
        raise ValueError("El resultado se sale del rango numérico")
    return valores


def a_numero(texto):
    """Convierte un texto en float finito; ValueError si no es posible."""
    valor = float(texto)
    if not math.isfinite(valor):
        raise ValueError(f"'{texto}' no es un número finito")
    return valor


def separar(linea):
    """Parte una línea como 'x ± dx ; y ± dy' en sus campos de texto."""
    return [campo for campo in _SEPARADORES.split(linea) if campo]


def limpiar_pantalla():
    """Limpia la terminal solo si se escribe en una (no al redirigir la salida)."""
    if sys.stdout.isatty():
        print("\033c", end="")


def leer_parametros(titulo, indicacion, cantidad, mensaje_error, argv=None):
    """Obtiene los parámetros numéricos de un programa de consola.

    Si hay argumentos de línea de comandos (argv; por defecto sys.argv[1:])
    los usa; si no, los pide por teclado mostrando título e indicación.
    cantidad es el número exacto de valores (None = cualquier cantidad).
    Ante datos inválidos imprime mensaje_error en stderr y termina con código 1.
    """
    if argv is None:
        argv = sys.argv[1:]

    if argv and argv[0] in ("-h", "--help"):
        print(titulo)
        print(indicacion)
        print("Pase los parámetros como argumentos o ejecute sin ellos para digitarlos.")
        sys.exit(0)

    interactivo = not argv
    if interactivo:
        limpiar_pantalla()
        print(titulo)
        print(indicacion)
        try:
            campos = separar(input())
        except EOFError:
            campos = []
        print()
    else:
        campos = [campo for texto in argv for campo in separar(texto)]

    try:
        valores = [a_numero(campo) for campo in campos]
    except ValueError:
        valores = None
    if valores is None or (cantidad is not None and len(valores) != cantidad):
        print(mensaje_error, file=sys.stderr)
        sys.exit(1)
    return valores


def calcular_o_salir(funcion, *args):
    """Ejecuta funcion(*args); si lanza ValueError imprime el mensaje en stderr y sale con 1."""
    try:
        return funcion(*args)
    except ValueError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
