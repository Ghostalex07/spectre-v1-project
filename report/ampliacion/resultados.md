# Resultados de la ampliación

<!-- fase 1 -->
## Fase 1

Sesiones v2 válidas: 20261221-174101-e3v2, 20261221-174215-e3v2, 20261221-174328-e3v2.
Derivado: `data/derived/ampliacion/e3_v1_vs_v2.csv`; figuras `figures/ampliacion/e3_v1_vs_v2_f1.png` y `e3_cost_64mib_v2_f1.png`.

- 4 KiB frente a v1 (medianas por condición; v1 agrupa las sesiones 20261125-141147 y 20261125-143804): mediana de |diferencia| baseline 2.6 %, LFENCE 0.2 %, máscara 6.9 %; máximo absoluto 27.5 % en una condición concreta. No hay un cambio sistemático a 4 KiB.
- 64 MiB, todas las predictibilidades, v2: LFENCE mediana 202.9 % (rango 10.4 a 836.6 %); máscara mediana 2.5 % (rango -10.6 a 10.2 %).
- 64 MiB e `inrange`, v2: LFENCE mediana 298.3 % (rango 16.7 a 836.6 %).

Conclusión: con v2, a 64 MiB el coste real mediano de LFENCE es 202.9 % y el de la máscara 2.5 %; LFENCE sigue siendo mucho más caro. El patrón de 4 KiB se mantiene sin cambio sistemático frente a v1.

<!-- fin fase 1 -->

<!-- fase 2 -->
## Fase 2

Sesión: `20261221-174638-f2`. Derivado: `data/derived/ampliacion/f2_core_freq_summary.csv`.

- Frecuencia del núcleo before: mediana 4.309 GHz (10 repeticiones); after: 4.325 GHz (10 repeticiones).
- TSC: 2295.654 MHz. L1d a 4 KiB: 2.14 ciclos TSC = 4.02 ciclos de núcleo.
- Diferencia before-after: 0.0157 GHz (throttling apreciable: no).

Conclusión: frecuencia real 4.32 GHz; L1d = 4.0 ciclos; el supuesto de 4 ciclos se confirma: sí.

<!-- fin fase 2 -->

<!-- fase 3 -->
## Fase 3

Sesión: `20261221-174807-f3`. Derivado: `data/derived/ampliacion/e1_hierarchy_hugepage_f3.csv`; figura `figures/ampliacion/e1_hierarchy_hugepage_f3.png`.

Con páginas grandes se mantiene la meseta de L3 hasta 32.0 MiB (último punto por debajo de 80 ns). `anon_hugepages_kb` máximo = 262144.

<!-- fin fase 3 -->

<!-- fase 4 -->
## Fase 4

Sesión: `20261221-175046-f4`. Umbral calibrado: **138** (valle entre p95 de acierto y p5 de fallo). Derivados: `f4_threshold.csv`, `e2_rates_f4.csv`.

| variante | aciertos/total | % correcto | IC95 | s | bytes correctos/s |
|---|---|---|---|---|---|
| baseline | 8000/8000 | 100.000 | [99.952; 100.000] | 381.391 | 20.9758 |
| lfence | 0/8000 | 0.000 | [0.000; 0.048] | 379.730 | 0.0000 |
| mask | 0/8000 | 0.000 | [0.000; 0.048] | 376.650 | 0.0000 |

Ancho de banda de baseline: 20.9758 bytes correctos/s. Un 0 % observado no demuestra invulnerabilidad: es la tasa estimada con estas 200 repeticiones y este umbral.

<!-- fin fase 4 -->

<!-- fase 5 -->
## Fase 5

Sesión: `20261221-175046-f4`. Derivados: `e2_train_sweep_f5.csv`, `e2_threshold_sweep_f5.csv`; figuras `e2_tasa_entrenamiento_f5.png`, `e2_tasa_umbral_f5.png`.

| entrenamientos | aciertos/total | % correcto | IC95 |
|---|---|---|---|
| 1 | 0/4000 | 0.000 | [0.000; 0.096] |
| 2 | 1403/4000 | 35.075 | [33.611; 36.568] |
| 3 | 4000/4000 | 100.000 | [99.904; 100.000] |
| 5 | 4000/4000 | 100.000 | [99.904; 100.000] |
| 8 | 4000/4000 | 100.000 | [99.904; 100.000] |
| 16 | 4000/4000 | 100.000 | [99.904; 100.000] |
| 32 | 4000/4000 | 100.000 | [99.904; 100.000] |

- Primer entrenamiento con tasa medida >= 90 %: 3.
- Rango de umbral con tasa esperada >= 90 %: 98 a 178 ciclos TSC.
- Modelo binomial aproximado con las CDF empíricas de E1 (1000 intentos, 5 ataques, 255 candidatos competidores). En el umbral medido T=138, el modelo predice 100.000 %.

<!-- fin fase 5 -->

<!-- fase 6 -->
## Fase 6

Clang no está instalado en esta máquina (`command -v clang` vacío). No se instala nada; la variante SLH y su coste se saltan. Queda como trabajo futuro.

<!-- fin fase 6 -->

<!-- fase 7 -->
## Fase 7

Sesión: `20261221-181608-f7`. Derivado: `compiler_study_f7.csv`; listados objdump en `data/derived/ampliacion/asm_e3_sweep_gcc_*_f7.txt`.

| compilador | optimización | máscara presente | sobrecoste mediano % | mín % | máx % |
|---|---|---|---|---|---|
| gcc | -O0 | si | 6.73 | -25.45 | 17.25 |
| gcc | -O2 | si | 1.10 | -12.64 | 29.41 |
| gcc | -O3 | si | -0.00 | -13.01 | 28.66 |

Nota: en `-O2` la máscara naïve de E2 compila a `cmovae`; en E3 el bucle `load_mask` usa ensamblador en línea para conservar `cmp/sbb/and`. Aquí se comprueba la variante E3 con gcc en tres niveles de optimización; no se dispone de Clang.

<!-- fin fase 7 -->

<!-- fase 8 -->
## Fase 8

Sesión: `20261221-181619-f8`. Derivado: `cache_map_f8.csv`, saltos en `cache_map_jumps_f8.csv`; figura `figures/ampliacion/cache_map_f8.png`.

| nivel | de (KiB) | a (KiB) | ciclos antes | ciclos después | salto |
|---|---|---|---|---|---|
| L1d | 32.0 | 40.0 | 2.1280 | 6.2996 | 2.96 |
| L2 | 512.0 | 640.0 | 12.2205 | 16.4220 | 1.34 |
| L3 | 16384.0 | 20480.0 | 90.5986 | 126.0510 | 1.39 |

Criterio de salto: cociente local >= 1.15 y diferencia >= 1 ciclo TSC; se agrupan saltos consecutivos y se toma el mayor de cada grupo. Los tres primeros grupos corresponden a L1d, L2 y L3 (tamaño al que se detecta el escalón y latencia después). El barrido opcional de `stride` para el tamaño de línea no se realizó.

<!-- fin fase 8 -->

<!-- fase 9 -->
## Fase 9

Sesiones v2: 20261221-174101-e3v2, 20261221-174215-e3v2, 20261221-174328-e3v2. Derivado: `e3_heatmap_f9.csv`; figuras `heatmap_baseline_f9.png`, `heatmap_lfence_f9.png`, `heatmap_mask_f9.png`.

- Baseline: color = tiempo base en ns por iteración.
- LFENCE y máscara: color = sobrecoste porcentual frente a baseline en la misma condición (W, predictibilidad y tamaño de array).
- Se usan las tres sesiones v2 agregadas por mediana; los mapas permiten comparar el patrón W × predictibilidad a 4 KiB y 64 MiB.

<!-- fin fase 9 -->

<!-- fase 10 -->
## Fase 10

Derivado: `thermal_freq_f10.csv`; figura `figures/ampliacion/frecuencia_termica_f10.png`.

- Instantáneas de frecuencia: 56. Rango de la mediana entre instantáneas: 4.274 a 4.328 GHz (variación 1.27 %).
- Implicación: una variación de frecuencia del núcleo de este orden cambia proporcionalmente el coste en ciclos de núcleo de una misma instrucción; las comparaciones en ns entre sesiones deben apoyarse en la frecuencia before/after registrada en cada sesión. El TSC no cambia.

<!-- fin fase 10 -->

<!-- fase 11 -->
## Fase 11

Generado `report/ampliacion/resumen.md` a partir de los derivados y secciones de fases anteriores.

<!-- fin fase 11 -->

<!-- fase 12 -->
## Fase 12

Herramientas comprobadas:

- `clang`: Ubuntu clang version 18.1.3 (1ubuntu1), paquete `clang 1:18.0-59~exp2` / `clang-18 1:18.1.3-1ubuntu1`.
- `perf`: perf version 6.8.12; paquetes `linux-tools-6.8.0-155-generic`, `linux-tools-6.8.0-155`, `linux-tools-common 6.8.0-155.155` (y `linux-tools-6.8.0-151*`).
- `cpupower`: cpupower 6.8.12.

Clang y perf están disponibles. El documento `ampliacion2.md` se movió a `docs/ampliacion2.md` en la rama `ampliacion`.

<!-- fin fase 12 -->

<!-- fase 13 -->
## Fase 13

Sesión: `20261221-190211-f13`. Derivados: `e3_slh_f13.csv`, `e3_slh_summary_f13.csv`, `e2_rates_slh_f13.csv`.

Coste E3 (mismo barrido sesión; sobrecoste porcentual frente a baseline de la misma sesión):

| variante | 4 KiB mediana % | 64 MiB mediana % | 64 MiB mín a máx % | 64 MiB inrange mediana % |
|---|---|---|---|---|
| lfence | 125.51 | 209.34 | 8.13 a 831.94 | 289.76 |
| mask | 7.00 | 2.15 | -11.15 a 12.54 | 1.95 |
| slh | 33.52 | 7.57 | -72.95 a 115.64 | 2.16 |

Eficacia E2 (umbral 138, 1000 intentos por byte, 200 repeticiones de 40 bytes, 8000 bytes por variante; baseline/LFENCE/máscara de la fase 4 y SLH medido en esta fase):

| variante | aciertos/total | % correcto | IC95 |
|---|---|---|---|
| baseline | 8000/8000 | 100.000 | [99.952; 100.000] |
| lfence | 0/8000 | 0.000 | [0.000; 0.048] |
| mask | 0/8000 | 0.000 | [0.000; 0.048] |
| slh | 0/8000 | 0.000 | [0.000; 0.048] |

<!-- fin fase 13 -->

<!-- fase 14 -->
## Fase 14

Sesión: `20261221-191352-f14`. Derivado: `data/derived/ampliacion/perf_counters_f14.csv`. Cada medida es `perf stat` sobre una ejecución de E3 con 1 bloque, 5 repeticiones y 200.000 iteraciones por repetición (1.000.000 iteraciones medidas); la generación de índices y la expulsión quedan fuera del bucle cronometrado pero sí forman parte del proceso contado.

| variante | array KiB | W | ciclos/iter | instruc./iter | IPC | fallos pred./iter | fallos caché/iter | stalled front. % | L2 fill/cycle |
|---|---|---|---|---|---|---|---|---|---|
| baseline | 4 | 0 | 258.368 | 151.392 | 0.586 | 2.566 | 1.444 | 14.40 | 0.453 |
| baseline | 4 | 8 | 271.719 | 191.749 | 0.706 | 2.566 | 1.399 | 13.74 | 0.453 |
| baseline | 65536 | 0 | 751.132 | 1173.905 | 1.563 | 7.602 | 3.169 | 15.00 | 0.362 |
| baseline | 65536 | 8 | 867.874 | 1214.099 | 1.399 | 7.618 | 3.200 | 13.13 | 0.452 |
| lfence | 4 | 0 | 272.489 | 150.736 | 0.553 | 2.568 | 1.322 | 13.64 | 0.449 |
| lfence | 4 | 8 | 294.475 | 192.775 | 0.655 | 2.565 | 1.039 | 12.50 | 0.423 |
| lfence | 65536 | 0 | 1171.942 | 1173.022 | 1.001 | 7.628 | 3.190 | 9.62 | 0.567 |
| lfence | 65536 | 8 | 1210.732 | 1214.511 | 1.003 | 7.629 | 3.192 | 9.32 | 0.558 |
| mask | 4 | 0 | 253.459 | 152.633 | 0.602 | 2.565 | 1.649 | 14.43 | 0.432 |
| mask | 4 | 8 | 254.291 | 194.660 | 0.765 | 2.563 | 1.117 | 13.99 | 0.421 |
| mask | 65536 | 0 | 740.614 | 1174.250 | 1.586 | 7.605 | 3.038 | 21.39 | 0.362 |
| mask | 65536 | 8 | 879.983 | 1215.848 | 1.382 | 7.604 | 3.290 | 12.27 | 0.460 |
| slh | 4 | 0 | 340.584 | 184.858 | 0.543 | 2.571 | 4.052 | 10.39 | 0.480 |
| slh | 4 | 8 | 287.917 | 200.763 | 0.697 | 2.567 | 4.042 | 12.29 | 0.488 |
| slh | 65536 | 0 | 813.646 | 970.026 | 1.192 | 7.599 | 5.672 | 13.06 | 0.395 |
| slh | 65536 | 8 | 854.492 | 987.841 | 1.156 | 7.624 | 5.917 | 12.77 | 0.417 |

- 4 KiB, W=0: IPC baseline 0.586, LFENCE 0.553, máscara 0.602; instrucciones/iteración 151.392, 150.736, 152.633; fallos de predicción por iteración 2.566, 2.568, 2.565; L2 fill/cycle 0.453, 0.449, 0.432.
- 4 KiB, W=0, SLH: IPC 0.543, instrucciones/iteración 184.858, fallos de predicción/iteración 2.571, fallos de caché/iteración 4.052 (baseline 1.444).
- 64 MiB, W=0: IPC baseline 1.563, LFENCE 1.001, máscara 1.586; instrucciones/iteración 1173.905, 1173.022, 1174.250; fallos de predicción por iteración 7.602, 7.628, 7.605; L2 fill/cycle 0.362, 0.567, 0.362.
- 64 MiB, W=0, SLH: IPC 1.192, instrucciones/iteración 970.026, fallos de predicción/iteración 7.599, fallos de caché/iteración 5.672 (baseline 3.169).
- Contadores `stalled-cycles-backend` no disponibles en esta CPU (`<not supported>`); se usa `stalled-cycles-frontend` y el contador de relleno pendiente de L2 (`l2_fill_pending.l2_fill_busy`).
- SLH aparece con Clang y `-mspeculative-load-hardening`; sus contadores se comparan en la misma tabla.

Lectura: a 64 MiB LFENCE baja el IPC de 1.56 a 1.00 sin cambiar los fallos de predicción ni las instrucciones por iteración, mientras que L2 fill/cycle sube de 0.36 a 0.57: es consistente con que serializa los accesos y pierde paralelismo de memoria. La máscara ejecuta algo más de instrucciones pero conserva IPC y contadores de memoria similares a baseline. SLH queda en un punto intermedio de IPC y añade fallos de caché, lo que ayuda a explicar su coste intermedio. Las cifras concretas de cada fila son las de la tabla.

<!-- fin fase 14 -->

<!-- fase 15 -->
## Fase 15

Sesión: `20261221-191512-f15`. Derivados: `fixed_vs_free_hierarchy_f15.csv`, `fixed_vs_free_e3_f15.csv`. Comparación con las medidas libres de las fases 1 y 3.

- Frecuencia del núcleo durante la sesión fija: mediana 2.254 GHz, mín 2.222, máx 2.257 (rango 0.035 GHz).

### E1 jerárquico: frecuencia libre frente a fija

| tamaño KiB | libre ciclos | fija ciclos | libre ns | fija ns | dif % |
|---|---|---|---|---|---|
| 4.0 | 2.1232 | 4.0815 | 0.925 | 1.778 | 92.23 |
| 6.0 | 2.1239 | 4.0822 | 0.925 | 1.778 | 92.20 |
| 8.0 | 2.1239 | 4.0823 | 0.925 | 1.778 | 92.21 |
| 12.0 | 2.1241 | 4.0841 | 0.925 | 1.779 | 92.27 |
| 16.0 | 2.1247 | 4.0881 | 0.926 | 1.781 | 92.41 |
| 24.0 | 2.1281 | 4.1046 | 0.927 | 1.788 | 92.88 |
| 32.0 | 2.1345 | 4.1404 | 0.930 | 1.804 | 93.98 |
| 48.0 | 6.3579 | 12.2489 | 2.770 | 5.336 | 92.66 |
| 64.0 | 6.3779 | 12.2819 | 2.778 | 5.350 | 92.57 |
| 96.0 | 6.3927 | 12.2826 | 2.785 | 5.350 | 92.13 |
| 128.0 | 6.3839 | 12.3022 | 2.781 | 5.359 | 92.71 |
| 192.0 | 6.3987 | 12.3477 | 2.787 | 5.379 | 92.97 |
| 256.0 | 6.4167 | 14.7728 | 2.795 | 6.435 | 130.22 |
| 384.0 | 10.3652 | 16.3314 | 4.515 | 7.114 | 57.56 |
| 512.0 | 13.1694 | 20.6704 | 5.737 | 9.004 | 56.96 |
| 768.0 | 19.9980 | 37.9746 | 8.711 | 16.542 | 89.89 |
| 1024.0 | 23.2662 | 42.5779 | 10.135 | 18.547 | 83.00 |
| 1536.0 | 25.1970 | 47.6709 | 10.976 | 20.766 | 89.19 |
| 2048.0 | 24.0884 | 50.4984 | 10.493 | 21.997 | 109.64 |
| 3072.0 | 25.6868 | 52.3628 | 11.189 | 22.809 | 103.85 |
| 4096.0 | 25.4832 | 53.6997 | 11.101 | 23.392 | 110.73 |
| 6144.0 | 27.5084 | 56.8172 | 11.983 | 24.750 | 106.54 |
| 8192.0 | 27.1051 | 72.6023 | 11.807 | 31.626 | 167.85 |
| 12288.0 | 37.3105 | 124.3314 | 16.253 | 54.159 | 233.23 |
| 16384.0 | 85.3455 | 138.3667 | 37.177 | 60.273 | 62.13 |
| 24576.0 | 153.3366 | 277.1367 | 66.794 | 120.722 | 80.74 |
| 32768.0 | 191.1878 | 320.0187 | 83.283 | 139.402 | 67.38 |
| 49152.0 | 223.5485 | 288.8024 | 97.379 | 125.804 | 29.19 |
| 65536.0 | 244.5474 | 311.7399 | 106.526 | 135.795 | 27.48 |
| 98304.0 | 258.3183 | 322.1514 | 112.525 | 140.331 | 24.71 |
| 131072.0 | 259.9084 | 332.2068 | 113.218 | 144.711 | 27.82 |
| 196608.0 | 267.6188 | 340.2879 | 116.576 | 148.231 | 27.15 |
| 262144.0 | 271.1566 | 347.7379 | 118.117 | 151.476 | 28.24 |

### E3: sobrecoste mediano por variante

| array KiB | variante | sobrecoste libre % | sobrecoste fija % | dif pp |
|---|---|---|---|---|
| 4 | lfence | 126.13 | 118.05 | -8.08 |
| 4 | mask | 5.99 | 0.20 | -5.79 |
| 65536 | lfence | 202.94 | 196.31 | -6.63 |
| 65536 | mask | 2.47 | 5.64 | 3.18 |

Lectura: la frecuencia fija elimina la variación térmica dentro de la sesión, pero se fijó en 2,3 GHz (mediana real 2.254 GHz), la mitad que la frecuencia libre (~4,3 GHz); por eso los tiempos absolutos en ns casi se duplican y no son comparables en valor absoluto con los libres. Lo que importa es la comparación relativa: los sobrecostes de E3 se mantienen en el mismo orden y magnitud (LFENCE a 64 MiB 202,94 % libre frente a 196,31 % fija; máscara 2,47 % frente a 5,64 %), y en E1 la L1d sigue en 4,08 ciclos TSC, que a 2.254 GHz son 4,0 ciclos de núcleo. Ni el coste relativo de las defensas ni la conclusión sobre L3 (escalones y mesetas) cambian al quitar la variación de frecuencia.

<!-- fin fase 15 -->

<!-- fase 17 -->
## Fase 17

Sesión: `20261221-192014-f17`. Derivado: `e1_hierarchy_hugepage_f17.csv`; figura `figures/ampliacion/e1_hierarchy_hugepage_f17.png`. `anon_hugepages_kb` máximo = 262144; en la Fase 3 fue 262144.

| tamaño KiB | ciclos | ns | anon_hugepages_kb |
|---|---|---|---|
| 4.0 | 2.1343 | 0.930 | 262144 |
| 6.0 | 2.1363 | 0.931 | 262144 |
| 8.0 | 2.1367 | 0.931 | 262144 |
| 12.0 | 2.1379 | 0.931 | 262144 |
| 16.0 | 2.1366 | 0.931 | 262144 |
| 24.0 | 2.1455 | 0.935 | 262144 |
| 32.0 | 2.1516 | 0.937 | 262144 |
| 48.0 | 6.3972 | 2.787 | 262144 |
| 64.0 | 6.4014 | 2.788 | 262144 |
| 96.0 | 6.4253 | 2.799 | 262144 |
| 128.0 | 6.4265 | 2.799 | 262144 |
| 192.0 | 6.4721 | 2.819 | 262144 |
| 256.0 | 6.6523 | 2.898 | 262144 |
| 384.0 | 9.6833 | 4.218 | 262144 |
| 512.0 | 13.1072 | 5.710 | 262144 |
| 768.0 | 20.5823 | 8.966 | 262144 |
| 1024.0 | 23.2026 | 10.107 | 262144 |
| 1536.0 | 24.9207 | 10.856 | 262144 |
| 2048.0 | 22.2424 | 9.689 | 262144 |
| 3072.0 | 24.1416 | 10.516 | 262144 |
| 4096.0 | 23.6326 | 10.294 | 262144 |
| 6144.0 | 24.3305 | 10.598 | 262144 |
| 8192.0 | 24.7017 | 10.760 | 262144 |
| 12288.0 | 29.5462 | 12.870 | 262144 |
| 16384.0 | 113.4674 | 49.427 | 262144 |
| 24576.0 | 199.4084 | 86.863 | 262144 |
| 32768.0 | 230.7934 | 100.534 | 262144 |
| 49152.0 | 245.7869 | 107.066 | 262144 |
| 65536.0 | 248.9642 | 108.450 | 262144 |
| 98304.0 | 257.7619 | 112.282 | 262144 |
| 131072.0 | 253.1226 | 110.261 | 262144 |
| 196608.0 | 258.9953 | 112.819 | 262144 |
| 262144.0 | 261.0529 | 113.716 | 262144 |

Con páginas grandes garantizadas la meseta de L3 por debajo de 80 ns llega hasta 16.0 MiB (Fase 3: 32.0 MiB). La fase es válida: `anon_hugepages_kb` > 0.

<!-- fin fase 17 -->

<!-- fase 18 -->
## Fase 18

Sesión: `20261222-073614-f18`. Derivado: `data/derived/ampliacion/stride_f18.csv`; figura `figures/ampliacion/stride_f18.png`. Barrido con un array de 128 KiB (cabe en L2 y en TLB), 2.000.000 accesos encadenados y 10 repeticiones por stride.

| stride (B) | ciclos/acceso | cargas L1 | fallos L1 | fallos L1 (%) | fallos caché (perf) |
|---|---|---|---|---|---|
| 8 | 4.107 | 41119280 | 2557306 | 6.22 | 95253 |
| 16 | 4.138 | 41142357 | 5052378 | 12.28 | 144323 |
| 32 | 4.215 | 41146434 | 10055808 | 24.44 | 253309 |
| 64 | 4.252 | 41203727 | 20057402 | 48.68 | 381534 |
| 128 | 5.323 | 41172873 | 20064173 | 48.73 | 17357535 |
| 256 | 5.311 | 41150322 | 20066812 | 48.76 | 9839643 |
| 512 | 5.389 | 41168568 | 20057333 | 48.72 | 7308204 |
| 1024 | 5.638 | 41175387 | 20533140 | 49.87 | 3792318 |

Tamaño de línea detectado: **64 bytes**. La fracción de fallos de L1-dcache crece con el stride (varias visitas por línea cuando el stride es menor que la línea) y se satura cuando cada acceso cae en una línea distinta; el primer stride que alcanza el 90 % de la meseta marca la línea. La asociatividad no se estima en este barrido: haría falta un test de conjuntos de conflicto con direcciones que colisionen en el mismo conjunto.

<!-- fin fase 18 -->

<!-- fase 19 -->
## Fase 19

Sesión: `20261222-075056-f19`. Derivados: `data/derived/ampliacion/e2_tuning_f19.csv`, `e2_errors_f19.csv`. Todas las medidas usan el secreto del propio programa y el umbral calibrado en la Fase 4 (138).

| tipo | attempts | train | runs | bytes | s | aciertos/total | % correcto | IC95 | bytes/s | bytes erróneos |
|---|---|---|---|---|---|---|---|---|---|---|
| attempt | 10 | 5 | 20 | 40 | 0.565 | 800/800 | 100.000 | [99.522; 100.000] | 1415.9292 | 0 |
| attempt | 20 | 5 | 20 | 40 | 1.105 | 796/800 | 99.500 | [98.721; 99.805] | 720.3620 | 4 |
| attempt | 50 | 5 | 20 | 40 | 2.717 | 800/800 | 100.000 | [99.522; 100.000] | 294.4424 | 0 |
| attempt | 100 | 5 | 20 | 40 | 5.414 | 800/800 | 100.000 | [99.522; 100.000] | 147.7651 | 0 |
| attempt | 200 | 5 | 20 | 40 | 10.726 | 800/800 | 100.000 | [99.522; 100.000] | 74.5851 | 0 |
| attempt | 500 | 5 | 20 | 40 | 26.688 | 800/800 | 100.000 | [99.522; 100.000] | 29.9760 | 0 |
| train | 100 | 1 | 20 | 40 | 4.872 | 0/800 | 0.000 | [0.000; 0.478] | 0.0000 | 800 |
| train | 100 | 2 | 20 | 40 | 4.978 | 271/800 | 33.875 | [30.679; 37.225] | 54.4395 | 529 |
| train | 100 | 3 | 20 | 40 | 5.113 | 800/800 | 100.000 | [99.522; 100.000] | 156.4639 | 0 |
| train | 100 | 5 | 20 | 40 | 5.308 | 800/800 | 100.000 | [99.522; 100.000] | 150.7159 | 0 |
| train | 100 | 8 | 20 | 40 | 5.619 | 800/800 | 100.000 | [99.522; 100.000] | 142.3741 | 0 |
| train | 100 | 16 | 20 | 40 | 6.463 | 800/800 | 100.000 | [99.522; 100.000] | 123.7815 | 0 |
| train | 100 | 32 | 20 | 40 | 8.268 | 800/800 | 100.000 | [99.522; 100.000] | 96.7586 | 0 |
| attempt | 4 | 5 | 20 | 40 | 0.239 | 800/800 | 100.000 | [99.522; 100.000] | 3347.2803 | 0 |
| attempt | 5 | 5 | 20 | 40 | 0.288 | 800/800 | 100.000 | [99.522; 100.000] | 2777.7778 | 0 |
| attempt | 6 | 5 | 20 | 40 | 0.341 | 798/800 | 99.750 | [99.093; 99.931] | 2340.1760 | 2 |
| attempt | 8 | 5 | 20 | 40 | 0.447 | 797/800 | 99.625 | [98.903; 99.872] | 1782.9978 | 3 |
| attempt | 1 | 5 | 20 | 40 | 0.083 | 713/800 | 89.125 | [86.778; 91.098] | 8590.3614 | 87 |
| attempt | 2 | 5 | 20 | 40 | 0.137 | 800/800 | 100.000 | [99.522; 100.000] | 5839.4161 | 0 |
| attempt | 3 | 5 | 20 | 40 | 0.192 | 800/800 | 100.000 | [99.522; 100.000] | 4166.6667 | 0 |
| confirm | 2 | 5 | 200 | 40 | 1.087 | 7985/8000 | 99.812 | [99.691; 99.886] | 7345.9062 | 15 |
| confirm | 3 | 5 | 200 | 40 | 1.594 | 7963/8000 | 99.537 | [99.363; 99.664] | 4995.6085 | 37 |
| confirm | 4 | 5 | 200 | 40 | 2.121 | 7976/8000 | 99.700 | [99.554; 99.798] | 3760.4903 | 24 |
| confirm | 10 | 5 | 200 | 40 | 5.178 | 7998/8000 | 99.975 | [99.909; 99.993] | 1544.6118 | 2 |
| confirm | 50 | 5 | 200 | 40 | 25.666 | 8000/8000 | 100.000 | [99.952; 100.000] | 311.6964 | 0 |
| confirm | 100 | 5 | 200 | 40 | 50.582 | 8000/8000 | 100.000 | [99.952; 100.000] | 158.1590 | 0 |

Mejor ancho de banda con 100 % de acierto en la confirmación (200 repeticiones, 8000 bytes): **311.6964 bytes/s** con attempts=50 y train=5. Los errores por bit se detallan en `e2_errors_f19.csv`. Los barridos rápidos usan 20 repeticiones (800 bytes): sus porcentajes del 100 % tienen IC amplio y algunos puntos (por ejemplo attempts=2) bajan al confirmarse con 200 repeticiones. El patrón de error por bit se concentra en los bits 0 a 6; el bit 7 (siempre 0 en el secreto ASCII) no presenta errores en estas medidas.

<!-- fin fase 19 -->

<!-- fase 16 -->
## Fase 16

- Estado **ON** (`20261222-075831-f16on`): `spectre_v1: Mitigation: usercopy/swapgs barriers and __user pointer sanitization`

| estado | variante | aciertos/total | % correcto | IC95 |
|---|---|---|---|---|
| ON | baseline | 2000/2000 | 100.000 | [99.808; 100.000] |
| ON | lfence | 0/2000 | 0.000 | [0.000; 0.192] |
| ON | mask | 0/2000 | 0.000 | [0.000; 0.192] |

| estado | array KiB | variante | ciclos/iter mediana | sobrecoste % (mín a máx) |
|---|---|---|---|---|
| ON | 4.0 | baseline | 11.47 | - |
| ON | 4.0 | lfence | 19.96 | 18.32 a 216.75 |
| ON | 4.0 | mask | 11.23 | -20.05 a 28.98 |
| ON | 65536.0 | baseline | 69.25 | - |
| ON | 65536.0 | lfence | 291.63 | 9.03 a 809.98 |
| ON | 65536.0 | mask | 71.08 | -1.80 a 25.19 |

La medición con las mitigaciones OFF no se realizó: el usuario pidió saltarla por decisión propia; por tanto no hay comparación ON/OFF. El volcado ON muestra `spectre_v1` mitigado y el portátil quedó con las mitigaciones activas.

<!-- fin fase 16 -->

<!-- fase 20 -->
## Fase 20

Reescrito `report/ampliacion/resumen.md` como informe autónomo de 376 líneas y 3832 palabras, con las secciones de contadores (Fase 14) y mitigaciones del kernel (Fase 16, solo ON).

<!-- fin fase 20 -->

<!-- fase 23 -->
## Fase 23

Sesión: `20261222-084457-f23`. Secreto binario: LCG de 40 bytes con semilla 20261223 (`--secret random`); umbral 138, 50 repeticiones de 40 bytes, 5 entrenamientos. Derivados: `e2_secret_binary_f23.csv`, `e2_secret_errors_f23.csv`; figura `e2_secret_bits_f23.png`.

| secreto | attempts | aciertos/total | % correcto | IC95 | bytes/s | bytes erróneos |
|---|---|---|---|---|---|---|
| ascii | 10 | 1988/2000 | 99.400 | [98.954; 99.656] | 1162.5731 | 12 |
| ascii | 50 | 2000/2000 | 100.000 | [99.808; 100.000] | 410.5090 | 0 |
| ascii | 100 | 2000/2000 | 100.000 | [99.808; 100.000] | 206.2494 | 0 |
| random | 10 | 1996/2000 | 99.800 | [99.487; 99.922] | 2012.0968 | 4 |
| random | 50 | 2000/2000 | 100.000 | [99.808; 100.000] | 411.6073 | 0 |
| random | 100 | 2000/2000 | 100.000 | [99.808; 100.000] | 205.8884 | 0 |

Errores en el bit 7 en estas medidas: ASCII 0 y binario 1. Con el secreto ASCII el bit 7 de todos los bytes es 0 y no puede fallar; con bytes binarios aleatorios el bit 7 también participa y pasa a fallar.

<!-- fin fase 23 -->

<!-- fase 24 -->
## Fase 24

Sesión: `20261222-085056-f24`. Derivados: `e3_ssv_f24.csv`, `e3_ssv_summary_f24.csv`, `e2_rates_ssv_f24.csv`.

### E3: coste de SSV

| variante | 4 KiB mediana % | mín % | máx % | 4 KiB inrange % |
|---|---|---|---|---|
| lfence | 118.07 | 17.73 | 211.79 | 158.34 |
| mask | -0.37 | -19.54 | 25.93 | -0.17 |
| ssv | 104.26 | 18.94 | 270.20 | 164.12 |

| variante | 64 MiB mediana % | mín % | máx % | 64 MiB inrange % |
|---|---|---|---|---|
| lfence | 205.00 | 8.82 | 795.12 | 295.04 |
| mask | 4.77 | -2.01 | 21.50 | 4.12 |
| ssv | 204.53 | 9.57 | 783.79 | 294.78 |

### E2: eficacia

| variante | aciertos/total | % correcto | IC95 |
|---|---|---|---|
| baseline | 8000/8000 | 100.000 | [99.952; 100.000] |
| lfence | 0/8000 | 0.000 | [0.000; 0.048] |
| mask | 0/8000 | 0.000 | [0.000; 0.048] |
| ssv | 0/8000 | 0.000 | [0.000; 0.048] |

A 64 MiB, SSV tiene mediana 204.53 %, LFENCE 205.00 % y la máscara 4.77 %. El desensamblado de `load_ssv` muestra `lfence`: en este GCC el builtin se materializa como barrera, así que SSV queda cerca de LFENCE en coste. En E2, SSV se mide con 200 repeticiones y umbral 138; un 0 % observado no demuestra invulnerabilidad.

<!-- fin fase 24 -->

<!-- fase 25 -->
## Fase 25

Sesión: `20261222-090053-f25`. Derivado: `data/derived/ampliacion/e2_channels_f25.csv`; figura `figures/ampliacion/e2_channels_f25.png`.

| canal | variante | umbral | aciertos/total | % correcto | IC95 | bytes/s | bytes erróneos |
|---|---|---|---|---|---|---|---|
| flushflush | baseline | 276 | 750/800 | 93.750 | [91.855; 95.227] | 189.5854 | 50 |
| flushflush | lfence | 276 | 0/800 | 0.000 | [0.000; 0.478] | 0.0000 | 800 |
| flushflush | mask | 276 | 0/800 | 0.000 | [0.000; 0.478] | 0.0000 | 800 |
| flushflush | slh | 276 | 0/800 | 0.000 | [0.000; 0.478] | 0.0000 | 800 |
| flushflush | ssv | 276 | 0/800 | 0.000 | [0.000; 0.478] | 0.0000 | 800 |
| flushreload | baseline | 138 | 800/800 | 100.000 | [99.522; 100.000] | 193.0036 | 0 |
| flushreload | lfence | 138 | 0/800 | 0.000 | [0.000; 0.478] | 0.0000 | 800 |
| flushreload | mask | 138 | 0/800 | 0.000 | [0.000; 0.478] | 0.0000 | 800 |
| flushreload | slh | 138 | 0/800 | 0.000 | [0.000; 0.478] | 0.0000 | 800 |
| flushreload | ssv | 138 | 0/800 | 0.000 | [0.000; 0.478] | 0.0000 | 800 |

- Flush+Reload con baseline: 800/800 (100.000 %), 193.0036 bytes/s. Flush+Flush con baseline: 750/800 (93.750 %), 189.5854 bytes/s. La pérdida de Flush+Flush frente a Flush+Reload es la esperable por usar el tiempo de `clflush` como indicador; las cuatro defensas (LFENCE, máscara, SLH y SSV) dejan ambos canales en 0 % en esta muestra.
- El ataque no depende de una sola técnica de canal lateral: Flush+Reload y Flush+Flush recuperan el secreto con baseline.
- **Prime+Probe no se midió**: en este ámbito requeriría construir conjuntos de evicción con direcciones físicas o páginas grandes equivalentes y, con el `array2` de stride 512 B, las 256 líneas candidatas caen en solo 8 conjuntos de L1d; queda como trabajo abierto en la hoja de ruta.

<!-- fin fase 25 -->

<!-- fase 26 -->
## Fase 26

Sesión: `20261222-090530-f26`. Derivado: `data/derived/ampliacion/energy_f26.csv`. Comprobación en `data/ryzen5pro5675u/20261222-090530-f26/rapl_check_f26.txt`.

`perf list` muestra `power/energy-pkg/ [Kernel PMU event]` y existe `/sys/class/powercap/intel-rapl:0`, pero `perf stat -e power/energy-pkg/` devuelve `<not supported>` en esta CPU AMD. No se instalan drivers ni se miden julios: la fase 26 queda documentada como no disponible.

<!-- fin fase 26 -->

<!-- fase 27 -->
## Fase 27

Sesión: `20261222-090813-f27`. Derivado: `data/derived/ampliacion/spec_window_f27.csv`; figura `figures/ampliacion/spec_window_f27.png`. El retardo se añade dentro de la rama `#else` (baseline) de `victim_function` como un bucle de `add $1` en ensamblador con `--delay N`; cada operación cuesta aproximadamente un ciclo más el bucle.

| retardo (operaciones add) | aciertos/total | % correcto | IC95 | bytes erróneos | bytes/s |
|---|---|---|---|---|---|
| 0 | 800/800 | 100.000 | [99.522; 100.000] | 0 | 202.4291 |
| 4 | 800/800 | 100.000 | [99.522; 100.000] | 0 | 203.3554 |
| 8 | 800/800 | 100.000 | [99.522; 100.000] | 0 | 199.1040 |
| 16 | 800/800 | 100.000 | [99.522; 100.000] | 0 | 201.9692 |
| 32 | 800/800 | 100.000 | [99.522; 100.000] | 0 | 201.9692 |
| 64 | 0/800 | 0.000 | [0.000; 0.478] | 800 | 0.0000 |
| 128 | 0/800 | 0.000 | [0.000; 0.478] | 800 | 0.0000 |
| 256 | 0/800 | 0.000 | [0.000; 0.478] | 800 | 0.0000 |

Último retardo con tasa >=50 %: **32** operaciones; primer retardo con tasa <50 %: **64**. La ventana alcanza aproximadamente entre **32 y 64 operaciones** de retardo; el salto es brusco en este barrido. No se ha calibrado en ciclos exactos la resolución del retardo; el resultado es una cota aproximada del orden de magnitud de la ventana.

<!-- fin fase 27 -->

<!-- fase 28 -->
## Fase 28

Sesión SMT off: `20261222-091055-f28`; sesión SMT on de referencia (fase 24): `20261222-085056-f24`. Derivado: `data/derived/ampliacion/smt_e3_f28.csv`; figura `figures/ampliacion/smt_e3_f28.png`. Con SMT off quedan 6 CPUs lógicas y el proceso se fija en CPU 2; con SMT on se usa la sesión f24.

| array KiB | variante | SMT on ciclos/iter | SMT off ciclos/iter | SMT on sobrecoste % | SMT off sobrecoste % | dif pp |
|---|---|---|---|---|---|---|
| 4.0 | baseline | 12.4464 | 12.6217 | 0.000 | 0.000 | - |
| 4.0 | lfence | 22.2231 | 21.9201 | 118.065 | 118.684 | 0.619 |
| 4.0 | mask | 12.3774 | 12.1199 | -0.374 | 0.470 | 0.844 |
| 65536.0 | baseline | 71.6662 | 71.9967 | 0.000 | 0.000 | - |
| 65536.0 | lfence | 300.4202 | 318.2915 | 205.004 | 210.994 | 5.990 |
| 65536.0 | mask | 74.0872 | 74.7743 | 4.771 | 2.431 | -2.340 |

Con SMT on el sobrecoste mediano de LFENCE es 118.06 % a 4 KiB y 205.00 % a 64 MiB; con SMT off, 118.68 % y 210.99 %. La máscara a 64 MiB pasa de 4.77 % con SMT on a 2.43 % con SMT off. SMT cambia el estado de la máquina pero no la conclusión cualitativa: LFENCE sigue siendo la defensa más cara y la máscara mucho más barata; las diferencias concretas entre sesiones son de tamaño comparable a la variabilidad de E3 ya observada. SMT se restauró a `on` tras la medida.

<!-- fin fase 28 -->

<!-- fase 29 -->
## Fase 29

Sesión: `20261222-091430-f29`. Derivado: `data/derived/ampliacion/assoc_f29.csv`; figura `figures/ampliacion/assoc_f29.png`. Se probó un prototipo `src/e1_assoc.c` basado en candidatos separados por 4 KiB (L1), 64 KiB (L2) y 1 MiB (L3), con `mmap` + `MADV_HUGEPAGE`, y se midió el tiempo de recarga del candidato 0 tras acceder a 1..N candidatos.

| nivel | stride B | vías | n | mediana ciclos | mín | máx |
|---|---|---|---|---|---|---|
| L1 | 4096 | 1 | 20 | 46.00 | 23.00 | 46.00 |
| L1 | 4096 | 2 | 20 | 46.00 | 23.00 | 46.00 |
| L1 | 4096 | 3 | 20 | 46.00 | 23.00 | 46.00 |
| L1 | 4096 | 4 | 20 | 46.00 | 23.00 | 46.00 |
| L1 | 4096 | 5 | 20 | 46.00 | 23.00 | 46.00 |
| L1 | 4096 | 6 | 20 | 46.00 | 23.00 | 46.00 |
| L1 | 4096 | 7 | 20 | 46.00 | 23.00 | 46.00 |
| L1 | 4096 | 8 | 20 | 46.00 | 23.00 | 46.00 |
| L1 | 4096 | 9 | 20 | 46.00 | 23.00 | 46.00 |
| L1 | 4096 | 10 | 20 | 34.50 | 23.00 | 46.00 |
| L1 | 4096 | 11 | 20 | 46.00 | 23.00 | 46.00 |
| L1 | 4096 | 12 | 20 | 46.00 | 23.00 | 46.00 |
| L1 | 4096 | 13 | 20 | 46.00 | 23.00 | 46.00 |
| L1 | 4096 | 14 | 20 | 46.00 | 23.00 | 46.00 |
| L1 | 4096 | 15 | 20 | 46.00 | 23.00 | 46.00 |
| L1 | 4096 | 16 | 20 | 46.00 | 23.00 | 46.00 |
| L2 | 65536 | 1 | 20 | 46.00 | 46.00 | 69.00 |
| L2 | 65536 | 2 | 20 | 46.00 | 46.00 | 69.00 |
| L2 | 65536 | 3 | 20 | 46.00 | 46.00 | 69.00 |
| L2 | 65536 | 4 | 20 | 46.00 | 46.00 | 69.00 |
| L2 | 65536 | 5 | 20 | 46.00 | 46.00 | 69.00 |
| L2 | 65536 | 6 | 20 | 46.00 | 46.00 | 69.00 |
| L2 | 65536 | 7 | 20 | 46.00 | 46.00 | 69.00 |
| L2 | 65536 | 8 | 20 | 46.00 | 46.00 | 69.00 |
| L2 | 65536 | 9 | 20 | 46.00 | 46.00 | 69.00 |
| L2 | 65536 | 10 | 20 | 46.00 | 23.00 | 69.00 |
| L2 | 65536 | 11 | 20 | 46.00 | 23.00 | 46.00 |
| L2 | 65536 | 12 | 20 | 46.00 | 23.00 | 46.00 |
| L2 | 65536 | 13 | 20 | 46.00 | 23.00 | 46.00 |
| L2 | 65536 | 14 | 20 | 46.00 | 23.00 | 46.00 |
| L2 | 65536 | 15 | 20 | 46.00 | 23.00 | 46.00 |
| L2 | 65536 | 16 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 1 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 2 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 3 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 4 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 5 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 6 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 7 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 8 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 9 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 10 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 11 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 12 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 13 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 14 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 15 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 16 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 17 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 18 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 19 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 20 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 21 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 22 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 23 | 20 | 46.00 | 23.00 | 46.00 |
| L3 | 1048576 | 24 | 20 | 46.00 | 23.00 | 46.00 |

**No se pudo estimar la asociatividad** con este experimento: las medianas son prácticamente planas (≈46 ciclos) y no aparecen escalones en el rango de vías medido. El prototipo no construye un conjunto de evicción efectivo (probablemente por el mapeo físico de las páginas, la política de reemplazo o la resolución de la medida); se deja como intento reproducible y trabajo abierto. No se afirma ningún número de vías para L1, L2 ni L3.

<!-- fin fase 29 -->
