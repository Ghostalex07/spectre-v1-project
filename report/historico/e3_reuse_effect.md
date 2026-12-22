# Efecto de reutilizar índices en E3 (diseño v1)

Generado por `analysis/e3_reuse_effect.py` a partir de los CSV existentes. No se ha ejecutado ninguna campaña nueva ni se han modificado los datos crudos.

En el diseño v1 los mismos 200 000 índices se reutilizaban en todas las medidas de una combinación. La primera medida de cada variante en una condición de 64 MiB paga los fallos de caché; las siguientes reaprovechan las mismas líneas. La tabla compara esa primera medida con la mediana del resto. `S1`, `S2`, ... numeran todas las sesiones de la máquina en orden de `session_id`, incluidas las excluidas.

## Primera medida frente al resto (W = 0, inrange)

| máquina | sesión | variante | primera (ns) | resto (ns) | diferencia |
|---|---|---|---:|---:|---:|
| `ryzen5pro4650g` | `S1` (`20261201-180834`) | `lfence` | 128.7 | 128.4 | 0.3 % |
| `ryzen5pro4650g` | `S2` (`20261201-183440`) | `lfence` | 128.7 | 128.6 | 0.0 % |
| `ryzen5pro5675u` | `S2` (`20261125-084943`) | `lfence` | 117.9 | 61.9 | 90.6 % |
| `ryzen5pro5675u` | `S3` (`20261125-141147`) | `lfence` | 117.0 | 44.7 | 161.9 % |
| `ryzen5pro5675u` | `S4` (`20261125-143804`) | `lfence` | 88.4 | 60.8 | 45.3 % |

## Todas las condiciones de 64 MiB

La tabla completa está en `data/derived/e3_reuse_effect.csv`. El efecto no aparece en todas las condiciones: dentro de cada combinación de array y predictibilidad los índices se generan una vez y se reutilizan en todos los valores de W, así que la primera condición (normalmente W = 0) es la que paga los fallos. En el 5675U varias condiciones superan 1,10×; en el 4650G casi ninguna, porque su L3 por CCX (4 MiB) no retiene las ~11 MiB que tocan los índices y la mayoría de medidas ya van a memoria.

| máquina | sesión | variante | condiciones | con primera > 1,10× | máximo |
|---|---|---|---:|---:|---:|
| `ryzen5pro4650g` | `S1` | `baseline` | 32 | 0 | 1.050× |
| `ryzen5pro4650g` | `S1` | `lfence` | 32 | 0 | 1.015× |
| `ryzen5pro4650g` | `S1` | `mask` | 32 | 0 | 1.057× |
| `ryzen5pro4650g` | `S2` | `baseline` | 32 | 0 | 1.067× |
| `ryzen5pro4650g` | `S2` | `lfence` | 32 | 0 | 1.011× |
| `ryzen5pro4650g` | `S2` | `mask` | 32 | 0 | 1.029× |
| `ryzen5pro5675u` | `S2` | `baseline` | 32 | 9 | 2.741× |
| `ryzen5pro5675u` | `S2` | `lfence` | 32 | 9 | 4.412× |
| `ryzen5pro5675u` | `S2` | `mask` | 32 | 10 | 3.526× |
| `ryzen5pro5675u` | `S3` | `baseline` | 32 | 11 | 2.897× |
| `ryzen5pro5675u` | `S3` | `lfence` | 32 | 10 | 4.299× |
| `ryzen5pro5675u` | `S3` | `mask` | 32 | 10 | 2.649× |
| `ryzen5pro5675u` | `S4` | `baseline` | 32 | 5 | 2.750× |
| `ryzen5pro5675u` | `S4` | `lfence` | 32 | 5 | 3.468× |
| `ryzen5pro5675u` | `S4` | `mask` | 32 | 3 | 1.725× |

## Posición dentro del grupo de tres variantes

El orden de las tres variantes se aleatoriza en cada bloque y repetición. Esta tabla resume la mediana por posición (0, 1, 2) para W = 0 e `inrange`; la tabla completa está en `data/derived/e3_reuse_positions.csv`.

| máquina | sesión | variante | posición 0 (ns) | posición 1 (ns) | posición 2 (ns) |
|---|---|---|---:|---:|---:|
| `ryzen5pro4650g` | `S1` | `baseline` | 19.7 | 19.7 | 19.7 |
| `ryzen5pro4650g` | `S1` | `lfence` | 128.3 | 128.5 | 128.4 |
| `ryzen5pro4650g` | `S1` | `mask` | 19.9 | 19.9 | 19.9 |
| `ryzen5pro4650g` | `S2` | `baseline` | 19.7 | 19.9 | 19.9 |
| `ryzen5pro4650g` | `S2` | `lfence` | 128.5 | 128.9 | 128.6 |
| `ryzen5pro4650g` | `S2` | `mask` | 20.1 | 20.0 | 20.1 |
| `ryzen5pro5675u` | `S2` | `baseline` | 13.2 | 11.2 | 12.4 |
| `ryzen5pro5675u` | `S2` | `lfence` | 51.5 | 66.4 | 53.0 |
| `ryzen5pro5675u` | `S2` | `mask` | 11.0 | 12.1 | 10.9 |
| `ryzen5pro5675u` | `S3` | `baseline` | 9.8 | 10.1 | 11.9 |
| `ryzen5pro5675u` | `S3` | `lfence` | 48.9 | 47.2 | 41.5 |
| `ryzen5pro5675u` | `S3` | `mask` | 11.5 | 11.7 | 10.7 |
| `ryzen5pro5675u` | `S4` | `baseline` | 11.5 | 11.8 | 12.1 |
| `ryzen5pro5675u` | `S4` | `lfence` | 62.8 | 60.8 | 60.3 |
| `ryzen5pro5675u` | `S4` | `mask` | 11.9 | 12.0 | 12.1 |

La diferencia entre la primera medida y el resto no es un efecto de posición: la primera medida de una variante puede caer en cualquier posición del grupo. Es el estado de la caché al empezar la combinación. El diseño v2 (`design_version=v2-fresh-evict`) genera índices nuevos por bloque y expulsa la caché antes de cada medida, de modo que estas cifras v1 no se mezclan con las v2.
