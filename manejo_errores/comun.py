"""
Utilidades compartidas por los programas de manejo de errores

Validación de datos, formato de resultados (cifras significativas y ASCII),
lectura de parámetros (por argumentos de línea de comandos o por teclado)
y salida ordenada de errores.

Copyright (C) 2026 Ray
SPDX-License-Identifier: GPL-3.0-or-later
"""

import math
import re
import sys
import unicodedata

# Los datos pueden separarse con espacios, ";" o "±":
# "5 0.1 ; 3 0.2" equivale a "5 0.1 3 0.2".
_SEPARADORES = re.compile(r"[\s;±]+")

# Símbolos que no tienen equivalente por simple quitado de tildes.
_REEMPLAZOS_ASCII = {"±": "+/-", "θ": "theta", "ⁿ": "^n", "²": "^2", "·": "*"}

# Modo ASCII de la consola: lo activa leer_parametros (opción --ascii o
# terminal sin soporte Unicode). Lo consulta mostrar().
_modo_ascii = False


# --- Validación (la usan las funciones de cálculo) ---------------------------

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


# --- Conversión de texto a número (sirve para consola y para una GUI) --------

def a_numero(texto):
    """Convierte un texto en float finito; ValueError si no es posible."""
    valor = float(texto)
    if not math.isfinite(valor):
        raise ValueError(f"'{texto}' no es un número finito")
    return valor


def separar(linea):
    """Parte una línea como 'x ± dx ; y ± dy' en sus campos de texto."""
    return [campo for campo in _SEPARADORES.split(linea) if campo]


# --- Formato de resultados (sirve para consola y para una GUI) ---------------

def a_ascii(texto):
    """Convierte un texto a ASCII: '±' -> '+/-', 'θ' -> 'theta', sin tildes."""
    for original, reemplazo in _REEMPLAZOS_ASCII.items():
        texto = texto.replace(original, reemplazo)
    descompuesto = unicodedata.normalize("NFKD", texto)
    sin_tildes = "".join(c for c in descompuesto if not unicodedata.combining(c))
    return sin_tildes.encode("ascii", "replace").decode("ascii")


def _fijo(numero, decimales):
    """Formatea con 'decimales' decimales (si es negativo, redondea a decenas, centenas...)."""
    if decimales >= 0:
        texto = f"{numero:.{decimales}f}"
    else:
        texto = f"{round(numero, decimales):.0f}"
    if texto.startswith("-") and float(texto) == 0:
        texto = texto[1:]  # evita "-0.0"
    return texto


def _valor_con_error(valor, error):
    """Formatea 'valor ± error' con la convención de laboratorio.

    El error lleva 1 cifra significativa (2 si empieza en 1) y el valor se
    redondea al mismo decimal. Con números muy grandes o muy pequeños usa
    notación científica: (3.2 ± 0.1)e-6.
    """
    mantisa, exponente = f"{error:.1e}".split("e")  # error con 2 cifras
    cifras = 2 if mantisa[0] == "1" else 1
    decimales = cifras - 1 - int(exponente)

    exp_mayor = math.floor(math.log10(max(abs(valor), error)))
    if exp_mayor >= 6 or exp_mayor < -3:
        escala = 10.0**exp_mayor
        decimales += exp_mayor
        return (f"({_fijo(valor / escala, decimales)} ± "
                f"{_fijo(error / escala, decimales)})e{exp_mayor:+d}")
    return f"{_fijo(valor, decimales)} ± {_fijo(error, decimales)}"


def formatear_resultado(valor, error=None, ascii=False):
    """Devuelve el resultado listo para mostrar.

    * Con error:    formatear_resultado(8.04, 0.2236) -> '8.0 ± 0.2'
    * Sin error:    formatear_resultado(0.123456)     -> '0.123' (3 cifras significativas)
    * ascii=True:   cambia '±' por '+/-' y quita tildes y símbolos no ASCII.
    """
    if error is None:
        texto = f"{valor:.3g}"
    elif not (math.isfinite(valor) and math.isfinite(error)):
        texto = f"{valor} ± {error}"
    elif error == 0:
        texto = f"{valor:.6g} ± 0"
    else:
        texto = _valor_con_error(valor, abs(error))
    return a_ascii(texto) if ascii else texto


# --- Interfaz de línea de comandos -------------------------------------------

def activar_ascii(activo=True):
    """Activa o desactiva el modo ASCII de mostrar()."""
    global _modo_ascii
    _modo_ascii = activo


def _consola_admite_unicode():
    codificacion = getattr(sys.stdout, "encoding", None)
    if not codificacion:
        return True  # salida sin codificación (por ejemplo, un buffer): se asume que sí
    try:
        "±θⁿ²Á".encode(codificacion)
    except (UnicodeEncodeError, LookupError):
        return False
    return True


def mostrar(texto="", archivo=None):
    """Imprime una línea (por defecto en stdout), en ASCII si el modo ASCII está activo."""
    if archivo is None:
        archivo = sys.stdout
    print(a_ascii(texto) if _modo_ascii else texto, file=archivo)


def limpiar_pantalla():
    """Limpia la terminal solo si se escribe en una (no al redirigir la salida)."""
    if sys.stdout.isatty():
        print("\033c", end="")


def leer_parametros(titulo, indicacion, cantidad, mensaje_error, argv=None):
    """Obtiene los parámetros numéricos de un programa de consola.

    Si hay argumentos de línea de comandos (argv; por defecto sys.argv[1:])
    los usa; si no, los pide por teclado mostrando título e indicación.
    La opción --ascii (o una terminal sin Unicode) activa la salida ASCII.
    cantidad es el número exacto de valores (None = cualquier cantidad).
    Ante datos inválidos imprime mensaje_error en stderr y termina con código 1.
    """
    if argv is None:
        argv = sys.argv[1:]
    activar_ascii("--ascii" in argv or not _consola_admite_unicode())
    argv = [argumento for argumento in argv if argumento != "--ascii"]

    if argv and argv[0] in ("-h", "--help"):
        mostrar(titulo)
        mostrar(indicacion)
        mostrar("Pase los parámetros como argumentos o ejecute sin ellos para digitarlos.")
        mostrar("Opción --ascii: salida solo con caracteres ASCII.")
        sys.exit(0)

    interactivo = not argv
    if interactivo:
        limpiar_pantalla()
        mostrar(titulo)
        mostrar(indicacion)
        try:
            campos = separar(input())
        except EOFError:
            campos = []
        mostrar()
    else:
        campos = [campo for texto in argv for campo in separar(texto)]

    try:
        valores = [a_numero(campo) for campo in campos]
    except ValueError:
        valores = None
    if valores is None or (cantidad is not None and len(valores) != cantidad):
        mostrar(mensaje_error, sys.stderr)
        sys.exit(1)
    return valores


def calcular_o_salir(funcion, *args):
    """Ejecuta funcion(*args); si lanza ValueError imprime el mensaje en stderr y sale con 1."""
    try:
        return funcion(*args)
    except ValueError as error:
        mostrar(str(error), sys.stderr)
        sys.exit(1)
