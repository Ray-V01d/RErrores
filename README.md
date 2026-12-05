# manejo-de-errores

Programas de consola para propagar errores de medición (laboratorio de física).
Cada módulo sirve como programa, como biblioteca y como pieza de una GUI.

## Instalación (comandos directos)

```
pipx install .          # desde la raíz del repo; deja los comandos disponibles en todo el sistema
suma 5 0.1 3 0.2        # x ± dx ; y ± dy
suma                    # sin argumentos: pide los datos por teclado
gauss 9.8 9.7 9.9 9.8   # datos de una medida
suma --ascii 5 0.1 3 0.2    # salida solo ASCII: 8.0 +/- 0.2
suma --help
```

Para actualizar tras un `git pull`: `pipx install --force .`. Para quitarlo: `pipx uninstall manejo-de-errores`.
Comandos: `angulo constante coseno division exponencial gauss logaritmo porcentaje potencia
producto resta seno suma tangente` (y `manejo-errores <operación> ...`).
No hay comando `ln` a propósito: chocaría con el `ln` del sistema; usa `logaritmo`.

## Sin instalar

```
python -m manejo_errores.suma 5 0.1 3 0.2
python -m manejo_errores suma 5 0.1 3 0.2      
```

Los datos pueden separarse con espacios, `;` o `±`. Los errores se imprimen en
`stderr` y el programa termina con código 1.

## Formato de la salida

Los resultados salen con cifras significativas (convención de laboratorio): el error
lleva 1 cifra (2 si empieza en 1) y el valor se redondea al mismo decimal:
`8.0 ± 0.2`, `9.812 ± 0.012`, `(3.20 ± 0.10)e-6`.
Con `--ascii` (o si la terminal no admite Unicode) se imprime `+/-`, sin tildes ni símbolos
como `θ`. Desde Python: `formatear_resultado(valor, error, ascii=False)` en `manejo_errores.comun`.

| Comando | Parámetros |
| --- | --- |
| `angulo` | `x` (cm, entre -69 y 69) |
| `constante` | `a x dx` |
| `coseno`, `seno`, `tangente` | `θ dθ` (radianes) |
| `exponencial`, `logaritmo` | `x dx` |
| `suma`, `resta`, `producto`, `division` | `x dx y dy` |
| `potencia` | `x dx n` |
| `porcentaje` | `v_teorico v_experimental` |
| `gauss` | `d1 d2 ... dn` (mínimo 2) |

## Biblioteca

```python
from manejo_errores.suma import suma_con_error
valor, error = suma_con_error(5, 0.1, 3, 0.2)
```

Las funciones no imprimen nada y lanzan `ValueError` con mensaje legible ante datos inválidos.

## Catálogo para una GUI (PySide6)

```python
from manejo_errores.operaciones import OPERACIONES, calcular

for clave, op in OPERACIONES.items():
    print(clave, op.titulo, op.formula, op.parametros, op.resultados)

try:
    valor, error = calcular("suma", 5, 0.1, 3, 0.2)
except ValueError as e:
    print(e)  # mostrar en un QMessageBox o en una etiqueta
```

`manejo_errores.comun.a_numero(texto)` convierte el texto de un `QLineEdit` a número finito y
`formatear_resultado(valor, error)` da el texto para mostrar en una etiqueta.

## Pruebas

```
python -m unittest discover -s tests
```

## Licencia

GPL-3.0-or-later (ver el encabezado de cada archivo; falta añadir el archivo `LICENSE`).