"""
Despachador: python -m manejo_errores <operación> [parámetros...]

Ejemplo: python -m manejo_errores suma 5 0.1 3 0.2

Copyright (C) 2026 Ray
SPDX-License-Identifier: GPL-3.0-or-later
"""

import sys

from .operaciones import OPERACIONES


def _ayuda(archivo=sys.stdout):
    print("Uso: python -m manejo_errores <operación> [parámetros...]", file=archivo)
    print("Operaciones:", ", ".join(sorted(OPERACIONES)), file=archivo)
    print("Sin parámetros, la operación los pide por teclado.", file=archivo)
    print("Opción --ascii: salida solo con caracteres ASCII.", file=archivo)
    print("Ejemplo: python -m manejo_errores suma 5 0.1 3 0.2", file=archivo)


def main(argv=None):
    """Ejecuta la operación indicada en argv[0]; devuelve el código de salida."""
    if argv is None:
        argv = sys.argv[1:]
    if not argv or argv[0] in ("-h", "--help"):
        _ayuda()
        return 0
    clave, resto = argv[0], argv[1:]
    if clave not in OPERACIONES:
        print(f"Operación desconocida: {clave}", file=sys.stderr)
        _ayuda(sys.stderr)
        return 1
    OPERACIONES[clave].main(resto)
    return 0


if __name__ == "__main__":
    sys.exit(main())
