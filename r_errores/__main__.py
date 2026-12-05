"""
Despachador: errores <operación> [parámetros...]
(sin instalar: python -m r_errores <operación> [parámetros...])

Ejemplo: errores suma 5 0.1 3 0.2

Acepta los mismos nombres que los comandos instalados (seno, coseno,
exponencial, logaritmo) y los nombres cortos de los módulos (sin, cos, exp, ln).

Copyright (C) 2026 Ray
SPDX-License-Identifier: GPL-3.0-or-later
"""

import sys

from .operaciones import OPERACIONES

# Nombre del comando instalado -> clave de la operación
NOMBRES = {
    "seno": "sin",
    "coseno": "cos",
    "exponencial": "exp",
    "logaritmo": "ln",
}


def _ayuda(archivo=None):
    if archivo is None:
        archivo = sys.stdout  # se resuelve al llamar, no al importar
    print("Uso: errores <operación> [parámetros...]", file=archivo)
    print("Sin instalar: python -m r_errores <operación> [parámetros...]", file=archivo)
    nombres = sorted((set(OPERACIONES) - set(NOMBRES.values())) | set(NOMBRES))
    print("Operaciones:", ", ".join(nombres), file=archivo)
    print("Sin parámetros, la operación los pide por teclado.", file=archivo)
    print("Opción --ascii: salida solo con caracteres ASCII.", file=archivo)
    print("Ejemplo: errores suma 5 0.1 3 0.2", file=archivo)


def main(argv=None):
    """Ejecuta la operación indicada en argv[0]; devuelve el código de salida."""
    if argv is None:
        argv = sys.argv[1:]
    if not argv or argv[0] in ("-h", "--help"):
        _ayuda()
        return 0
    clave, resto = NOMBRES.get(argv[0], argv[0]), argv[1:]
    if clave not in OPERACIONES:
        print(f"Operación desconocida: {argv[0]}", file=sys.stderr)
        _ayuda(sys.stderr)
        return 1
    OPERACIONES[clave].main(resto)
    return 0


if __name__ == "__main__":
    sys.exit(main())
