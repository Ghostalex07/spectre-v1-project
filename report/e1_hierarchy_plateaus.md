# Mesetas de E1 jerárquico

Criterio: para L1d/L2/L3 se usan los tamaños en [25 %, 75 %] de la
capacidad de cada nivel. Para memoria se usa todo tamaño >= 2·L3 (o el
mayor medido si no hay ficha de L3). Las capacidades se toman de
`env_<machine_id>.txt`; L1d/L2 se dividen por instancia.

| machine_id | nivel | capacidad | rango usado | puntos | muestras | ciclos/carga | IC95 | ns/carga | ciclos núcleo aprox. | frec. núcleo GHz | estado |
|---|---|---:|---|---:|---:|---:|---|---:|---:|---:|---|
| `ryzen5pro4650g` | L1d | 32.00 KiB | 8.00 KiB–24.00 KiB | 4 | 120 | 3.491 | [3.490, 3.493] | 0.945 | 4.000 | 4.231 | ok |
| `ryzen5pro4650g` | L2 | 512.00 KiB | 128.00 KiB–384.00 KiB | 4 | 120 | 10.274 | [10.239, 10.444] | 2.782 | 11.771 | 4.231 | ok |
| `ryzen5pro4650g` | L3 | 4.00 MiB | 1.00 MiB–3.00 MiB | 4 | 120 | 35.603 | [35.127, 35.931] | 9.640 | 40.790 | 4.231 | ok |
| `ryzen5pro4650g` | memoria | — | >= 8.00 MiB | 11 | 330 | 463.030 | [452.512, 467.325] | 125.379 | 530.487 | 4.231 | ok |
| `ryzen5pro5675u` | L1d | 32.00 KiB | 8.00 KiB–24.00 KiB | 4 | 120 | 2.128 | [2.126, 2.130] | 0.927 | 4.000 | 4.315 | ok |
| `ryzen5pro5675u` | L2 | 512.00 KiB | 128.00 KiB–384.00 KiB | 4 | 120 | 6.721 | [6.697, 6.816] | 2.928 | 12.634 | 4.315 | ok |
| `ryzen5pro5675u` | L3 | 16.00 MiB | 4.00 MiB–6.00 MiB | 2 | 60 | 28.148 | [27.837, 28.608] | 12.261 | 52.912 | 4.315 | ok |
| `ryzen5pro5675u` | memoria | — | >= 32.00 MiB | 7 | 210 | 274.747 | [271.456, 279.088] | 119.680 | 516.468 | 4.315 | ok |

L1d = 4 ciclos de núcleo es una **referencia supuesta** para Zen 2 y
Zen 3, no un resultado. Por eso la fila L1d solo sirve para fijar la
escala; L2, L3 y memoria son las conversiones que se interpretan.
La frecuencia de núcleo efectiva se estima como `4 / ns_L1d` y tiene
la incertidumbre del supuesto y de la frecuencia TSC.

## L3: ventana antigua y ventana limitada por TLB

La ventana antigua usaba hasta el 75 % de la L3 (12 MiB en el 5675U)
y podía incluir fallos de TLB. La nueva limita la L3 a
`min(0.75 · L3 visible, 6 MiB)`. La referencia de TLB es una
estimación: `PENDIENTE: referencia` (ver `docs/bibliografia.md`, «Afirmaciones sin fuente primaria»).

| machine_id | rango antiguo | ciclos antiguos | rango nuevo | ciclos nuevos |
|---|---|---:|---|---:|
| `ryzen5pro4650g` | 1.00 MiB–3.00 MiB | 35.603 | 1.00 MiB–3.00 MiB | 35.603 |
| `ryzen5pro5675u` | 4.00 MiB–12.00 MiB | 30.264 | 4.00 MiB–6.00 MiB | 28.148 |

Un estado `sin-ficha` indica que falta la ficha de entorno;
`sin-muestras` indica que el barrido no tiene puntos en la ventana.
No se rellenan cifras que los datos no contienen.
