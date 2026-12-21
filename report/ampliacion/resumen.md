# Resumen de la ampliación

Informe autónomo generado desde los derivados de `data/derived/ampliacion/` y las secciones de `resultados.md`. No modifica la memoria entregada.

## 1. E3 v2: coste real de las mitigaciones

Se ejecutaron tres sesiones de E3 con `design_version=v2-fresh-evict` (índices nuevos por bloque y expulsión fresca de 64 MiB).

![E3 v1 vs v2](../../figures/ampliacion/e3_v1_vs_v2.png)

![Coste 64 MiB v2](../../figures/ampliacion/e3_cost_64mib_v2.png)

## 1. Fase 1

Sesiones v2 válidas: 20261221-174101-e3v2, 20261221-174215-e3v2, 20261221-174328-e3v2.
Derivado: `data/derived/ampliacion/e3_v1_vs_v2.csv`; figuras `figures/ampliacion/e3_v1_vs_v2.png` y `e3_cost_64mib_v2.png`.

- 4 KiB frente a v1 (medianas por condición; v1 agrupa las sesiones 20261125-141147 y 20261125-143804): mediana de |diferencia| baseline 2.6 %, LFENCE 0.2 %, máscara 6.9 %; máximo absoluto 27.5 % en una condición concreta. No hay un cambio sistemático a 4 KiB.
- 64 MiB, todas las predictibilidades, v2: LFENCE mediana 202.9 % (rango 10.4 a 836.6 %); máscara mediana 2.5 % (rango -10.6 a 10.2 %).
- 64 MiB e `inrange`, v2: LFENCE mediana 298.3 % (rango 16.7 a 836.6 %).

Conclusión: con v2, a 64 MiB el coste real mediano de LFENCE es 202.9 % y el de la máscara 2.5 %; LFENCE sigue siendo mucho más caro. El patrón de 4 KiB se mantiene sin cambio sistemático frente a v1.

## 2. Fase 2

Sesión: `20261221-174638-f2`. Derivado: `data/derived/ampliacion/f2_core_freq_summary.csv`.

- Frecuencia del núcleo before: mediana 4.309 GHz (10 repeticiones); after: 4.325 GHz (10 repeticiones).
- TSC: 2295.654 MHz. L1d a 4 KiB: 2.14 ciclos TSC = 4.02 ciclos de núcleo.
- Diferencia before-after: 0.0157 GHz (throttling apreciable: no).

Conclusión: frecuencia real 4.32 GHz; L1d = 4.0 ciclos; el supuesto de 4 ciclos se confirma: sí.

## 3. Fase 3

Sesión: `20261221-174807-f3`. Derivado: `data/derived/ampliacion/e1_hierarchy_hugepage_f3.csv`; figura `figures/ampliacion/e1_hierarchy_hugepage_f3.png`.

Con páginas grandes se mantiene la meseta de L3 hasta 32.0 MiB (último punto por debajo de 80 ns). `anon_hugepages_kb` máximo = 262144.

## 4. Fase 4

Sesión: `20261221-175046-f4`. Umbral calibrado: **138** (valle entre p95 de acierto y p5 de fallo). Derivados: `f4_threshold.csv`, `e2_rates_f4.csv`.

| variante | aciertos/total | % correcto | IC95 | s | bytes correctos/s |
|---|---|---|---|---|---|
| baseline | 8000/8000 | 100.000 | [99.952; 100.000] | 381.391 | 20.9758 |
| lfence | 0/8000 | 0.000 | [0.000; 0.048] | 379.730 | 0.0000 |
| mask | 0/8000 | 0.000 | [0.000; 0.048] | 376.650 | 0.0000 |

Ancho de banda de baseline: 20.9758 bytes correctos/s. Un 0 % observado no demuestra invulnerabilidad: es la tasa estimada con estas 200 repeticiones y este umbral.

## 5. Fase 5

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

## 6. Fase 6

Clang no está instalado en esta máquina (`command -v clang` vacío). No se instala nada; la variante SLH y su coste se saltan. Queda como trabajo futuro.

## 7. Fase 7

Sesión: `20261221-181608-f7`. Derivado: `compiler_study_f7.csv`; listados objdump en `data/derived/ampliacion/asm_e3_sweep_gcc_*.txt`.

| compilador | optimización | máscara presente | sobrecoste mediano % | mín % | máx % |
|---|---|---|---|---|---|
| gcc | -O0 | si | 6.73 | -25.45 | 17.25 |
| gcc | -O2 | si | 1.10 | -12.64 | 29.41 |
| gcc | -O3 | si | -0.00 | -13.01 | 28.66 |

Nota: en `-O2` la máscara naïve de E2 compila a `cmovae`; en E3 el bucle `load_mask` usa ensamblador en línea para conservar `cmp/sbb/and`. Aquí se comprueba la variante E3 con gcc en tres niveles de optimización; no se dispone de Clang.

## 8. Fase 8

Sesión: `20261221-181619-f8`. Derivado: `cache_map_f8.csv`, saltos en `cache_map_jumps_f8.csv`; figura `figures/ampliacion/cache_map_f8.png`.

| nivel | de (KiB) | a (KiB) | ciclos antes | ciclos después | salto |
|---|---|---|---|---|---|
| L1d | 32.0 | 40.0 | 2.1280 | 6.2996 | 2.96 |
| L2 | 512.0 | 640.0 | 12.2205 | 16.4220 | 1.34 |
| L3 | 16384.0 | 20480.0 | 90.5986 | 126.0510 | 1.39 |

Criterio de salto: cociente local >= 1.15 y diferencia >= 1 ciclo TSC; se agrupan saltos consecutivos y se toma el mayor de cada grupo. Los tres primeros grupos corresponden a L1d, L2 y L3 (tamaño al que se detecta el escalón y latencia después). El barrido opcional de `stride` para el tamaño de línea no se realizó.

## 9. Fase 9

Sesiones v2: 20261221-174101-e3v2, 20261221-174215-e3v2, 20261221-174328-e3v2. Derivado: `e3_heatmap_f9.csv`; figuras `heatmap_baseline.png`, `heatmap_lfence.png`, `heatmap_mask.png`.

- Baseline: color = tiempo base en ns por iteración.
- LFENCE y máscara: color = sobrecoste porcentual frente a baseline en la misma condición (W, predictibilidad y tamaño de array).
- Se usan las tres sesiones v2 agregadas por mediana; los mapas permiten comparar el patrón W × predictibilidad a 4 KiB y 64 MiB.

## 10. Fase 10

Derivado: `thermal_freq_f10.csv`; figura `figures/ampliacion/frecuencia_termica_f10.png`.

- Instantáneas de frecuencia: 56. Rango de la mediana entre instantáneas: 4.274 a 4.328 GHz (variación 1.27 %).
- Implicación: una variación de frecuencia del núcleo de este orden cambia proporcionalmente el coste en ciclos de núcleo de una misma instrucción; las comparaciones en ns entre sesiones deben apoyarse en la frecuencia before/after registrada en cada sesión. El TSC no cambia.

## 11. Qué cambia y qué queda abierto

- **Cambia:** el coste de LFENCE y de la máscara con 64 MiB se mide con v2, sin el artefacto de primera medida; se conoce la frecuencia real del núcleo y se recalcula L1d; se separan L3 y TLB con páginas grandes; E2 mide tasas con IC y explora entrenamientos y umbral; se documenta el mapa fino de caché y los heatmaps de coste; se registra la variación térmica de frecuencia.
- **Se mantiene:** las conclusiones de la memoria entregada sobre el coste relativo LFENCE frente a máscara, la utilidad de E1 para calibrar el umbral y la necesidad de no extrapolar la PoC.
- **Abierto:** no hay Clang, por lo que no se mide SLH; el barrido de `stride` para tamaño de línea no se realizó; la campaña E2 usa un único umbral por sesión y 100–200 repeticiones; la tasa 0 % no demuestra invulnerabilidad; la frecuencia del núcleo varía durante la campaña y las comparaciones entre sesiones deben usar before/after.
