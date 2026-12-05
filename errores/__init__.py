"""
Manejo de errores: propagación de incertidumbres de medición

Cada módulo (suma, resta, producto, ...) es a la vez:
  * un programa de consola:  python -m manejo_errores.suma 5 0.1 3 0.2
  * una biblioteca:          from manejo_errores.suma import suma_con_error
  * una pieza de catálogo para interfaces gráficas (PySide6):
                             from manejo_errores.operaciones import OPERACIONES, calcular

Este __init__ no importa los submódulos a propósito, para que
"python -m manejo_errores.<módulo>" funcione sin advertencias.

Copyright (C) 2026 Ray
SPDX-License-Identifier: GPL-3.0-or-later
"""

__version__ = "0.2.0"
