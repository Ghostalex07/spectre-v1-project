# Resultados de la ampliación

<!-- fase 1 -->
## Fase 1

Sesiones v2 válidas: 20261221-174101-e3v2, 20261221-174215-e3v2, 20261221-174328-e3v2.
Derivado: `data/derived/ampliacion/e3_v1_vs_v2.csv`; figuras `figures/ampliacion/e3_v1_vs_v2.png` y `e3_cost_64mib_v2.png`.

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

Sesión: `20261221-175046-f4`. Derivados: `e2_train_sweep_f5.csv`, `e2_threshold_sweep_f5.csv`; figuras `e2_tasa_entrenamiento.png`, `e2_tasa_umbral.png`.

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

Sesión: `20261221-181608-f7`. Derivado: `compiler_study_f7.csv`; listados objdump en `data/derived/ampliacion/asm_e3_sweep_gcc_*.txt`.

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

Sesiones v2: 20261221-174101-e3v2, 20261221-174215-e3v2, 20261221-174328-e3v2. Derivado: `e3_heatmap_f9.csv`; figuras `heatmap_baseline.png`, `heatmap_lfence.png`, `heatmap_mask.png`.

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
