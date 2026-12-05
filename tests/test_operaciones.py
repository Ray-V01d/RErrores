"""
Pruebas de los programas de manejo de errores

Ejecutar desde la raíz del repositorio:  python -m unittest discover -s tests

Copyright (C) 2026 Ray
SPDX-License-Identifier: GPL-3.0-or-later
"""

import io
import math
import unittest
from contextlib import redirect_stderr, redirect_stdout

from r_errores import __main__ as despachador
from r_errores.comun import a_ascii, formatear_resultado
from r_errores import operaciones
from r_errores.angulo import calcular_angulo
from r_errores.constante import multiplicar_por_constante
from r_errores.cos import coseno_con_error
from r_errores.division import dividir_con_error
from r_errores.exp import exponencial_con_error
from r_errores.gauss import estadisticas
from r_errores.ln import logaritmo_con_error
from r_errores.porcentaje import error_relativo_porcentual
from r_errores.potencia import potencia_con_error
from r_errores.producto import producto_con_error
from r_errores.resta import resta_con_error
from r_errores.sin import seno_con_error
from r_errores.suma import suma_con_error
from r_errores.tangente import tangente_con_error
from r_errores import angulo, gauss, ln, porcentaje, suma


class TestCalculos(unittest.TestCase):
    def test_suma_y_resta(self):
        v, e = suma_con_error(5, 0.1, 3, 0.2)
        self.assertAlmostEqual(v, 8)
        self.assertAlmostEqual(e, math.sqrt(0.05))
        v, e = resta_con_error(5, 0.1, 3, 0.2)
        self.assertAlmostEqual(v, 2)
        self.assertAlmostEqual(e, math.sqrt(0.05))

    def test_producto_y_division(self):
        v, e = producto_con_error(2, 0.1, 3, 0.2)
        self.assertAlmostEqual(v, 6)
        self.assertAlmostEqual(e, 6 * math.sqrt((0.1 / 2) ** 2 + (0.2 / 3) ** 2))
        v, e = dividir_con_error(6, 0.3, 3, 0.2)
        self.assertAlmostEqual(v, 2)
        self.assertAlmostEqual(e, 2 * math.sqrt((0.3 / 6) ** 2 + (0.2 / 3) ** 2))

    def test_producto_y_division_con_cero(self):
        with self.assertRaises(ValueError):
            producto_con_error(0, 0.1, 3, 0.2)
        with self.assertRaises(ValueError):
            dividir_con_error(0, 0.1, 3, 0.2)  # antes: ZeroDivisionError
        with self.assertRaises(ValueError):
            dividir_con_error(6, 0.1, 0, 0.2)

    def test_constante(self):
        self.assertEqual(multiplicar_por_constante(-2, 3, 0.1), (-6, 0.2))

    def test_potencia(self):
        v, e = potencia_con_error(2, 0.1, 3)
        self.assertAlmostEqual(v, 8)
        self.assertAlmostEqual(e, 1.2)
        self.assertAlmostEqual(potencia_con_error(-2, 0.1, 3)[0], -8)

    def test_potencia_casos_limite(self):
        with self.assertRaises(ValueError):
            potencia_con_error(0, 0.1, 0.5)
        with self.assertRaises(ValueError):
            potencia_con_error(-2, 0.1, 0.5)  # antes: "math domain error"
        with self.assertRaises(ValueError):
            potencia_con_error(10, 0.1, 400)  # antes: OverflowError

    def test_exp(self):
        v, e = exponencial_con_error(0, 0.1)
        self.assertAlmostEqual(v, 1)
        self.assertAlmostEqual(e, 0.1)
        with self.assertRaises(ValueError):
            exponencial_con_error(1000, 0.1)  # antes: OverflowError

    def test_ln(self):
        v, e = logaritmo_con_error(math.e, 0.1)
        self.assertAlmostEqual(v, 1)
        self.assertAlmostEqual(e, 0.1 / math.e)
        for x in (0, -1):
            with self.assertRaises(ValueError):
                logaritmo_con_error(x, 0.1)

    def test_trigonometricas(self):
        v, e = seno_con_error(0, 0.1)
        self.assertAlmostEqual(v, 0)
        self.assertAlmostEqual(e, 0.1)
        v, e = coseno_con_error(0, 0.1)
        self.assertAlmostEqual(v, 1)
        self.assertAlmostEqual(e, 1 - math.cos(0.1))
        v, e = tangente_con_error(0, 0.1)
        self.assertAlmostEqual(v, 0)
        self.assertAlmostEqual(e, 0.1)

    def test_tangente_asintota(self):
        with self.assertRaises(ValueError):
            tangente_con_error(math.pi / 2, 0.1)  # antes: devolvía ~1.6e16
        with self.assertRaises(ValueError):
            tangente_con_error(-math.pi / 2, 0.1)

    def test_gauss(self):
        prom, sigma, error = estadisticas([1, 2, 3, 4, 5])
        self.assertAlmostEqual(prom, 3)
        self.assertAlmostEqual(sigma, math.sqrt(2.5))
        self.assertAlmostEqual(error, math.sqrt(2.5) / math.sqrt(5))

    def test_gauss_pocos_datos(self):
        for datos in ([], [1]):
            with self.assertRaises(ValueError):
                estadisticas(datos)

    def test_porcentaje(self):
        self.assertAlmostEqual(error_relativo_porcentual(10, 9), 10)
        with self.assertRaises(ValueError):
            error_relativo_porcentual(0, 1)

    def test_angulo(self):
        self.assertAlmostEqual(calcular_angulo(0), 0)
        self.assertAlmostEqual(calcular_angulo(69), 180)
        for x in (69.1, -70):
            with self.assertRaises(ValueError):
                calcular_angulo(x)

    def test_rechaza_nan_e_infinito(self):
        malos = (float("nan"), float("inf"), -float("inf"))
        for malo in malos:
            with self.assertRaises(ValueError):
                suma_con_error(malo, 0.1, 3, 0.2)
            with self.assertRaises(ValueError):
                seno_con_error(malo, 0.1)  # antes: "math domain error"
            with self.assertRaises(ValueError):
                calcular_angulo(malo)  # antes: NaN pasaba el rango
            with self.assertRaises(ValueError):
                estadisticas([1, 2, malo])

    def test_rechaza_incertidumbre_negativa(self):
        with self.assertRaises(ValueError):
            suma_con_error(1, -0.1, 2, 0.1)
        with self.assertRaises(ValueError):
            exponencial_con_error(1, -0.1)

    def test_valores_enormes_no_desbordan_en_suma(self):
        v, e = suma_con_error(1e200, 1e200, 1e200, 1e200)  # antes: OverflowError
        self.assertTrue(math.isfinite(e))


class TestFormato(unittest.TestCase):
    def test_un_decimal_con_error_de_una_cifra(self):
        self.assertEqual(formatear_resultado(8.04, 0.2236), "8.0 ± 0.2")

    def test_error_que_empieza_en_uno_lleva_dos_cifras(self):
        self.assertEqual(formatear_resultado(9.8123, 0.0123), "9.812 ± 0.012")
        self.assertEqual(formatear_resultado(1234.5678, 12.3), "1235 ± 12")

    def test_error_mayor_que_el_valor_redondea_a_decenas(self):
        self.assertEqual(formatear_resultado(1234.5, 350), "1200 ± 400")

    def test_no_muestra_cero_negativo(self):
        self.assertEqual(formatear_resultado(-0.0001, 0.2), "0.0 ± 0.2")

    def test_notacion_cientifica(self):
        self.assertEqual(formatear_resultado(3.2e-6, 1e-7), "(3.20 ± 0.10)e-6")
        self.assertEqual(formatear_resultado(2.5e8, 3e6), "(2.50 ± 0.03)e+8")

    def test_error_cero_y_valor_sin_error(self):
        self.assertEqual(formatear_resultado(5, 0), "5 ± 0")
        self.assertEqual(formatear_resultado(0.123456), "0.123")
        self.assertEqual(formatear_resultado(180.0), "180")

    def test_no_finitos_no_fallan(self):
        self.assertIn("nan", formatear_resultado(float("nan"), 0.1))

    def test_ascii(self):
        self.assertEqual(formatear_resultado(8.04, 0.2236, ascii=True), "8.0 +/- 0.2")
        self.assertEqual(a_ascii("Ángulo θ ± dθ, (x')ⁿ ñ"), "Angulo theta +/- dtheta, (x')^n n")
        self.assertTrue(formatear_resultado(3.2e-6, 1e-7, ascii=True).isascii())


def ejecutar(funcion, argv):
    """Ejecuta funcion(argv) y devuelve (código de salida, stdout, stderr)."""
    salida, errores = io.StringIO(), io.StringIO()
    codigo = 0
    with redirect_stdout(salida), redirect_stderr(errores):
        try:
            resultado = funcion(argv)
            if isinstance(resultado, int):
                codigo = resultado
        except SystemExit as fin:
            codigo = fin.code
    return codigo, salida.getvalue(), errores.getvalue()


class TestLineaDeComandos(unittest.TestCase):
    def test_parametros_por_argumentos(self):
        codigo, salida, _ = ejecutar(suma.main, ["5", "0.1", "3", "0.2"])
        self.assertEqual(codigo, 0)
        self.assertIn("8.0 ± 0.2", salida)

    def test_punto_y_coma_como_separador(self):
        _, salida, _ = ejecutar(suma.main, ["5", "0.1", ";", "3", "0.2"])
        self.assertIn("8.0", salida)

    def test_numero_negativo_como_argumento(self):
        codigo, salida, _ = ejecutar(suma.main, ["-5", "0.1", "-3", "0.2"])
        self.assertEqual(codigo, 0)
        self.assertIn("-8.0 ± 0.2", salida)

    def test_cantidad_incorrecta(self):
        codigo, _, errores = ejecutar(suma.main, ["5", "0.1"])
        self.assertEqual(codigo, 1)
        self.assertIn("4 números", errores)

    def test_texto_no_numerico_y_nan(self):
        for malo in ("abc", "nan", "inf"):
            codigo, _, _ = ejecutar(suma.main, [malo, "0.1", "3", "0.2"])
            self.assertEqual(codigo, 1)

    def test_error_de_dominio_sale_con_codigo_1(self):
        codigo, salida, errores = ejecutar(ln.main, ["-1", "0.1"])
        self.assertEqual(codigo, 1)
        self.assertEqual(salida, "")
        self.assertIn("mayor que 0", errores)

    def test_opcion_ascii(self):
        _, salida, _ = ejecutar(suma.main, ["--ascii", "5", "0.1", "3", "0.2"])
        self.assertIn("8.0 +/- 0.2", salida)
        self.assertTrue(salida.isascii())

    def test_ascii_en_ayuda_y_errores(self):
        _, salida, _ = ejecutar(angulo.main, ["--ascii", "--help"])
        self.assertTrue(salida.isascii())
        _, _, errores = ejecutar(angulo.main, ["--ascii", "80"])
        self.assertTrue(errores.isascii())

    def test_el_modo_ascii_no_se_pega_a_la_siguiente_ejecucion(self):
        ejecutar(suma.main, ["--ascii", "5", "0.1", "3", "0.2"])
        _, salida, _ = ejecutar(suma.main, ["5", "0.1", "3", "0.2"])
        self.assertIn("±", salida)

    def test_gauss_muestra_media_con_error(self):
        _, salida, _ = ejecutar(gauss.main, ["9.8", "9.7", "9.9", "9.8"])
        self.assertIn("Media (mesurando) = 9.80 ± 0.04", salida)

    def test_porcentaje_y_angulo(self):
        _, salida, _ = ejecutar(porcentaje.main, ["10", "9"])
        self.assertIn("Err% = 10 %", salida)
        _, salida, _ = ejecutar(angulo.main, ["69"])
        self.assertIn("Ángulo = 180 grados", salida)

    def test_ayuda(self):
        codigo, salida, _ = ejecutar(suma.main, ["--help"])
        self.assertEqual(codigo, 0)
        self.assertIn("SUMA", salida)

    def test_despachador(self):
        codigo, salida, _ = ejecutar(despachador.main, ["suma", "5", "0.1", "3", "0.2"])
        self.assertEqual(codigo, 0)
        self.assertIn("8.0", salida)
        codigo, _, _ = ejecutar(despachador.main, ["noexiste"])
        self.assertEqual(codigo, 1)

    def test_despachador_acepta_los_nombres_de_los_comandos(self):
        for nombre in ("seno", "sin"):
            codigo, salida, _ = ejecutar(despachador.main, [nombre, "0", "0.1"])
            self.assertEqual(codigo, 0)
            self.assertIn("sin(x')", salida)

    def test_ayuda_del_despachador_usa_los_nombres_de_los_comandos(self):
        _, salida, _ = ejecutar(despachador.main, ["--help"])
        self.assertIn("seno", salida)
        self.assertIn("logaritmo", salida)
        self.assertNotIn(" ln", salida)


class TestCatalogo(unittest.TestCase):
    def test_estan_las_catorce_operaciones(self):
        esperadas = {"angulo", "constante", "cos", "division", "exp", "gauss", "ln",
                     "porcentaje", "potencia", "producto", "resta", "sin", "suma", "tangente"}
        self.assertEqual(set(operaciones.OPERACIONES), esperadas)

    def test_calcular_devuelve_tuplas(self):
        self.assertEqual(len(operaciones.calcular("suma", 5, 0.1, 3, 0.2)), 2)
        self.assertEqual(len(operaciones.calcular("angulo", 10)), 1)
        self.assertEqual(len(operaciones.calcular("porcentaje", 10, 9)), 1)
        self.assertEqual(len(operaciones.calcular("gauss", 1, 2, 3, 4)), 3)

    def test_calcular_valida(self):
        with self.assertRaises(ValueError):
            operaciones.calcular("noexiste", 1)
        with self.assertRaises(ValueError):
            operaciones.calcular("suma", 1, 2)
        with self.assertRaises(ValueError):
            operaciones.calcular("ln", -1, 0.1)

    def test_numero_de_resultados_coincide_con_la_descripcion(self):
        ejemplos = {"suma": (5, 0.1, 3, 0.2), "angulo": (10,), "gauss": (1, 2, 3),
                    "porcentaje": (10, 9), "potencia": (2, 0.1, 3), "constante": (2, 3, 0.1)}
        for clave, valores in ejemplos.items():
            resultado = operaciones.calcular(clave, *valores)
            self.assertEqual(len(resultado), len(operaciones.OPERACIONES[clave].resultados))


if __name__ == "__main__":
    unittest.main()
