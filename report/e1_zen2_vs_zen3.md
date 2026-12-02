# E1 jerárquico: Zen 2 frente a Zen 3

Conversión de las mesetas de `e1_hierarchy_plateaus.csv` a ns y a
ciclos de núcleo aproximados. **L1d = 4 ciclos es una referencia
supuesta** de la documentación de Zen 2/Zen 3, no un resultado de este
trabajo; por eso la fila L1d solo fija la escala. L2, L3 y memoria son
las conversiones que se interpretan, con la incertidumbre del supuesto
y de la frecuencia TSC.

| máquina | arquitectura | nivel | TSC MHz | ciclos | IC95 ciclos | ns | IC95 ns | ciclos núcleo aprox. | IC95 núcleo | frec. núcleo GHz |
|---|---|---|---:|---:|---|---:|---|---:|---|---:|
| `ryzen5pro4650g` | Zen 2 / Renoir | L1d | 3693.04 | 3.49 | [3.49, 3.49] | 0.95 | [0.95, 0.95] | 4.00 | [4.00, 4.00] | 4.23 |
| `ryzen5pro4650g` | Zen 2 / Renoir | L2 | 3693.04 | 10.27 | [10.24, 10.44] | 2.78 | [2.77, 2.83] | 11.77 | [11.73, 11.97] | 1.44 |
| `ryzen5pro4650g` | Zen 2 / Renoir | L3 | 3693.04 | 35.60 | [35.13, 35.93] | 9.64 | [9.51, 9.73] | 40.79 | [40.24, 41.17] | 0.41 |
| `ryzen5pro4650g` | Zen 2 / Renoir | memoria | 3693.04 | 463.03 | [452.51, 467.32] | 125.38 | [122.53, 126.54] | 530.49 | [518.44, 535.41] | 0.03 |
| `ryzen5pro5675u` | Zen 3 / Cezanne | L1d | 2295.68 | 2.13 | [2.13, 2.13] | 0.93 | [0.93, 0.93] | 4.00 | [4.00, 4.00] | 4.32 |
| `ryzen5pro5675u` | Zen 3 / Cezanne | L2 | 2295.68 | 6.72 | [6.70, 6.82] | 2.93 | [2.92, 2.97] | 12.63 | [12.59, 12.81] | 1.37 |
| `ryzen5pro5675u` | Zen 3 / Cezanne | L3 | 2295.68 | 28.15 | [27.84, 28.61] | 12.26 | [12.13, 12.46] | 52.91 | [52.33, 53.78] | 0.33 |
| `ryzen5pro5675u` | Zen 3 / Cezanne | memoria | 2295.68 | 274.75 | [271.46, 279.09] | 119.68 | [118.25, 121.57] | 516.47 | [510.28, 524.63] | 0.03 |
