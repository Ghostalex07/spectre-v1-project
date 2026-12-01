# Mesetas de E1 jerárquico

Criterio: para L1d/L2/L3 se usan los tamaños en [25 %, 75 %] de la
capacidad de cada nivel. Para memoria se usa todo tamaño >= 2·L3 (o el
mayor medido si no hay ficha de L3). Las capacidades se toman de
`env_<machine_id>.txt`; L1d/L2 se dividen por instancia.

| machine_id | nivel | capacidad | rango usado | puntos | muestras | ciclos/carga | IC95 | estado |
|---|---|---:|---|---:|---:|---:|---|---|
| `intel-i5-1235u` | L1d | 35.20 KiB | 8.80 KiB–26.40 KiB | 3 | 90 | 2.928 | [2.911, 2.942] | ok |
| `intel-i5-1235u` | L2 | 1.62 MiB | 416.00 KiB–1.22 MiB | 3 | 90 | 10.983 | [10.829, 11.947] | ok |
| `intel-i5-1235u` | L3 | 12.00 MiB | 3.00 MiB–9.00 MiB | 4 | 120 | 48.371 | [44.044, 52.052] | ok |
| `intel-i5-1235u` | memoria | — | >= 24.00 MiB | 8 | 240 | 239.025 | [238.174, 240.026] | ok |

Un estado `sin-ficha` indica que falta la ficha de entorno;
`sin-muestras` indica que el barrido no tiene puntos en la ventana.
No se rellenan cifras que los datos no contienen.
