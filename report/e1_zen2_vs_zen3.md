# E1 jerárquico: Zen 2 frente a Zen 3

Conversión de las mesetas de `e1_hierarchy_plateaus.csv` a ns y a
ciclos de núcleo. Las columnas `core_*` conservan la conversión antigua
con **L1d = 4 ciclos como referencia supuesta** de la documentación de
Zen 2/Zen 3. Las columnas `core_*_measured` usan la frecuencia de núcleo
medida con `src/core_freq.c` antes y después de E1 jerárquico; si no hay
medida, quedan vacías y no se rellenan con la frecuencia nominal.

| máquina | arquitectura | nivel | TSC MHz | ciclos | IC95 ciclos | ns | IC95 ns | ciclos núcleo (L1d=4) | IC95 núcleo | frec. estimada GHz | ciclos núcleo medidos | frec. medida GHz |
|---|---|---|---:|---:|---|---:|---|---:|---|---:|---:|---:|
| `ryzen5pro4650g` | Zen 2 / Renoir | L1d | 3693.04 | 3.49 | [3.49, 3.49] | 0.95 | [0.95, 0.95] | 4.00 | [4.00, 4.00] | 4.23 | n/a | n/a |
| `ryzen5pro4650g` | Zen 2 / Renoir | L2 | 3693.04 | 10.27 | [10.24, 10.44] | 2.78 | [2.77, 2.83] | 11.77 | [11.73, 11.97] | 1.44 | n/a | n/a |
| `ryzen5pro4650g` | Zen 2 / Renoir | L3 | 3693.04 | 35.60 | [35.13, 35.93] | 9.64 | [9.51, 9.73] | 40.79 | [40.24, 41.17] | 0.41 | n/a | n/a |
| `ryzen5pro4650g` | Zen 2 / Renoir | memoria | 3693.04 | 463.03 | [452.51, 467.32] | 125.38 | [122.53, 126.54] | 530.49 | [518.44, 535.41] | 0.03 | n/a | n/a |
| `ryzen5pro5675u` | Zen 3 / Cezanne | L1d | 2295.68 | 2.13 | [2.13, 2.13] | 0.93 | [0.93, 0.93] | 4.00 | [4.00, 4.00] | 4.32 | n/a | n/a |
| `ryzen5pro5675u` | Zen 3 / Cezanne | L2 | 2295.68 | 6.72 | [6.70, 6.82] | 2.93 | [2.92, 2.97] | 12.63 | [12.59, 12.81] | 1.37 | n/a | n/a |
| `ryzen5pro5675u` | Zen 3 / Cezanne | L3 | 2295.68 | 28.15 | [27.84, 28.61] | 12.26 | [12.13, 12.46] | 52.91 | [52.33, 53.78] | 0.33 | n/a | n/a |
| `ryzen5pro5675u` | Zen 3 / Cezanne | memoria | 2295.68 | 274.75 | [271.46, 279.09] | 119.68 | [118.25, 121.57] | 516.47 | [510.28, 524.63] | 0.03 | n/a | n/a |
