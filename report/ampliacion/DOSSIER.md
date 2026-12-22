# Dossier de resultados — entrega y ampliación

Documento único para leer de corrido qué se preguntó, qué salió y qué se concluyó en el proyecto **Spectre V1** (UNIE). Reúne la entrega congelada (memoria v17) y las dos partes de la ampliación (fases 0–30). Todas las cifras están tomadas de los CSV enlazados; el registro técnico completo está en [`resultados.md`](resultados.md) y [`BITACORA.md`](BITACORA.md).

- Memoria extendida: [`../memoria-extendida/memoria-extendida.pdf`](../memoria-extendida/memoria-extendida.pdf).
- Entrega: [`../entrega/memoria.pdf`](../entrega/memoria.pdf), etiqueta `entrega-memoria-v17`; presentación [`../entrega/presentacion.pdf`](../entrega/presentacion.pdf), etiqueta `entrega-presentacion-v10`.
- Trabajo integrado en `main` (fases 0–30); las etiquetas `entrega-*` no se movieron.
- Datos de la ampliación: [`../../data/derived/ampliacion/`](../../data/derived/ampliacion/); figuras: [`../../figures/ampliacion/`](../../figures/ampliacion/).
- Faltan medidas OFF de la fase 16: el usuario pidió saltar ese experimento; ver la sección de mitigaciones.

---

# Parte I — La entrega (memoria v17)

## I.1 E1: caracterización de la caché

**Qué se preguntó.** ¿Se pueden medir las capacidades y latencias de L1d, L2 y L3, y comparar Zen 2 con Zen 3?

**Qué salió.** Con la ventana común de 1–3 MiB, la meseta de L3 es **9,64 ns** en el Ryzen 5 PRO 4650G (Zen 2) y **11,28 ns** en el Ryzen 5 PRO 5675U (Zen 3), un **+17,0 %** ([`e1_l3_plateau_common.csv`](../../data/derived/e1_l3_plateau_common.csv)). La L3 útil del 4650G es de 4 MiB por CCX; la del 5675U, 16 MiB. El escalón de L3 aparece en 4 MiB y 8 MiB respectivamente, coherente con la documentación.

**Conclusión.** El harness E1 distingue caché y memoria y reproduce la diferencia de arquitectura. Las diferencias en ciclos TSC no son latencias de núcleo si no se conoce la frecuencia; por eso se usan ns y la frecuencia del núcleo se mide aparte (Parte II).

## I.2 E3: coste de LFENCE y de la máscara

**Qué se preguntó.** ¿Cuánto cuesta proteger el acceso con LFENCE frente a enmascarar el índice, en las dos microarquitecturas?

**Qué salió.** En E3 v1 (128 condiciones, 4 KiB y 64 MiB, W de 0 a 64 y cuatro predictibilidades), LFENCE añade entre **+10,78 % y +648,45 %** en las condiciones no afectadas por reutilización de índices, y la máscara entre **−3,77 % y +22,43 %**. El 95 % de los intervalos de LFENCE y baseline no se solapan en 125 de 128 condiciones; las tres excepciones son del 5675U con 64 MiB ([`e3_sweep_summary.csv`](../../data/derived/e3_sweep_summary.csv), [`revision_summary.csv`](../../data/derived/revision_summary.csv)).

**Conclusión.** LFENCE es mucho más caro que la máscara y su coste depende de W y de la microarquitectura. El ensamblador importa: la máscara escrita en C puede desaparecer o convertirse en `cmov` si el compilador optimiza demasiado.

## I.3 E2: modelo conceptual y PoC ilustrativa

**Qué se preguntó.** ¿Cómo se explica el ataque y qué predice un modelo sencillo?

**Qué salió.** El modelo de predictor de 2 bits y el canal de caché reproducen la traza del ataque; en la PoC ilustrativa de 40 bytes, sin defensa se recuperan 40/40 y con LFENCE o máscara 0/40. No es una medida de tasa: es una ilustración del mecanismo.

**Conclusión.** La eficacia de las mitigaciones se argumenta con la documentación y el modelo, y se comprueba como PoC cualitativa; la tasa real se mide en la ampliación (Parte II, Fase 4).

---

# Parte II — Ampliación sin privilegios (fases 1–11)

## II.1 Fase 1 — E3 v2: coste real y efecto de primera medida

**Qué se preguntó.** ¿Cuánto cambiaba E3 al eliminar la reutilización de índices y el efecto de primera medida?

**Qué salió.** Tres sesiones v2 (`20261221-174101-e3v2`, `20261221-174215-e3v2`, `20261221-174328-e3v2`). A 64 MiB, LFENCE tiene mediana **202,9 %** (rango 10,4–836,6 %) y la máscara **2,5 %** (rango −10,6–10,2 %); con 64 MiB e `inrange`, LFENCE 298,3 % (16,7–836,6 %). A 4 KiB, la mediana de diferencia absoluta respecto a v1 es 2,6 % baseline, 0,2 % LFENCE y 6,9 % máscara, con máximo 27,5 % ([`e3_v1_vs_v2.csv`](../../data/derived/ampliacion/e3_v1_vs_v2.csv)).

**Conclusión.** El coste real a 64 MiB confirma que LFENCE es mucho más caro; a 4 KiB no hay cambio sistemático frente a la entrega. Figuras: [`e3_v1_vs_v2_f1.png`](../../figures/ampliacion/e3_v1_vs_v2_f1.png), [`e3_cost_64mib_v2_f1.png`](../../figures/ampliacion/e3_cost_64mib_v2_f1.png).

## II.2 Fase 2 — Frecuencia real del núcleo

**Qué se preguntó.** ¿A qué frecuencia real corre el núcleo y cuántos ciclos de núcleo cuesta un acierto de L1d?

**Qué salió.** Mediana 4,309 GHz antes y 4,325 GHz después (10 repeticiones cada una), TSC 2295,654 MHz. L1d a 4 KiB: 2,1363 ciclos TSC = **4,0157 ciclos de núcleo** ([`f2_core_freq_summary.csv`](../../data/derived/ampliacion/f2_core_freq_summary.csv)). El margen before-after es 0,0157 GHz.

**Conclusión.** Frecuencia real **4,32 GHz**; L1d ≈ **4,0 ciclos**, lo que confirma el supuesto de la memoria. No hay throttling apreciable en la sesión.

## II.3 Fase 3 — L3 frente a TLB con páginas grandes pedidas por `madvise`

**Qué se preguntó.** ¿La meseta de L3 está limitada por capacidad o por TLB?

**Qué salió.** Con `MADV_HUGEPAGE`, `anon_hugepages_kb` máximo 262144 y la meseta por debajo de 80 ns llegó hasta **32 MiB** en el análisis de esta fase ([`e1_hierarchy_hugepage_f3.csv`](../../data/derived/ampliacion/e1_hierarchy_hugepage_f3.csv)).

**Conclusión preliminar y corrección.** La Fase 3 concluyó 32 MiB, pero la Fase 17, con páginas grandes **garantizadas** (`vm.nr_hugepages=256`), encontró **16 MiB** (el salto a 24 MiB ya da 86,9 ns). La cifra que debe citarse es **16 MiB**; la de 32 MiB queda como resultado preliminar con `madvise`. Figura de la Fase 3: [`e1_hierarchy_hugepage_f3.png`](../../figures/ampliacion/e1_hierarchy_hugepage_f3.png).

## II.4 Fase 4 — E2 real: tasa, IC95 y ancho de banda

**Qué se preguntó.** ¿Recupera el ataque real los bytes del secreto del propio programa y a qué velocidad?

**Qué salió.** Umbral 138 (valle entre p95 de acierto 46 y p5 de fallo 230; [`f4_threshold.csv`](../../data/derived/ampliacion/f4_threshold.csv)). Con 200 repeticiones de 40 bytes (8000 bytes por variante), umbral 138 y 1000 intentos por byte:

| Variante | Aciertos/total | % correcto | IC95 | Bytes/s |
|---|---|---|---|---|
| baseline | 8000/8000 | 100,000 | [99,952; 100,000] | 20,98 |
| LFENCE | 0/8000 | 0,000 | [0,000; 0,048] | 0 |
| máscara | 0/8000 | 0,000 | [0,000; 0,048] | 0 |

([`e2_rates_f4.csv`](../../data/derived/ampliacion/e2_rates_f4.csv)).

**Conclusión.** El ataque funciona sin defensa y las dos defensas lo frenan en esta prueba. Un 0 % observado **no demuestra invulnerabilidad**: es la tasa estimada con 200 repeticiones y un umbral concreto.

## II.5 Fase 5 — Entrenamientos y modelo de umbral

**Qué se preguntó.** ¿Cuántos entrenamientos necesita el predictor y qué umbral funciona?

**Qué salió.** Con 1 entrenamiento, 0/4000 (0 %); con 2, 1403/4000 (35,1 %); con 3, 5, 8, 16 y 32, 4000/4000 (100 %). El primer punto ≥90 % es **3 entrenamientos**. El rango de umbral con tasa esperada ≥90 % es **98 a 178 ciclos TSC**; en T=138 el modelo predice 100 % ([`e2_train_sweep_f5.csv`](../../data/derived/ampliacion/e2_train_sweep_f5.csv), [`e2_threshold_sweep_f5.csv`](../../data/derived/ampliacion/e2_threshold_sweep_f5.csv)).

**Conclusión.** El ataque necesita al menos 3 entrenamientos y el umbral útil es amplio; figuras [`e2_tasa_entrenamiento_f5.png`](../../figures/ampliacion/e2_tasa_entrenamiento_f5.png) y [`e2_tasa_umbral_f5.png`](../../figures/ampliacion/e2_tasa_umbral_f5.png).

## II.6 Fase 6 — Clang/SLH (aplazada en la parte 1)

**Qué se preguntó.** ¿Se puede medir la defensa SLH de Clang?

**Qué salió.** Clang no estaba instalado en la Fase 6; se anotó y se saltó. Se midió después en la Fase 13.

## II.7 Fase 7 — Estudio de compilador (GCC)

**Qué se preguntó.** ¿Sobrevive la máscara al optimizador y cambia su coste?

**Qué salió.** Con GCC −O0, −O2 y −O3 la máscara está presente (en E3, ensamblador `cmp/sbb/and`); el sobrecoste mediano baja de 6,73 % a 1,10 % y −0,00 % respectivamente ([`compiler_study_f7.csv`](../../data/derived/ampliacion/compiler_study_f7.csv); listados `data/derived/ampliacion/asm_e3_sweep_gcc_*_f7.txt`).

**Conclusión.** El compilador conserva la máscara explícita, pero el sobrecoste depende del nivel de optimización; en E2 la máscara naïve se convierte en `cmov`, por eso E3 usa ensamblador en línea.

## II.8 Fase 8 — Mapa fino de caché

**Qué se preguntó.** ¿Dónde están los escalones de L1d, L2 y L3 en un barrido fino?

**Qué salió.** Tres saltos: L1d de 32 a 40 KiB (2,1280→6,2996 ciclos, ×2,96), L2 de 512 a 640 KiB (12,2205→16,4220, ×1,34) y L3 de 16384 a 20480 KiB (90,5986→126,0510, ×1,39) ([`cache_map_jumps_f8.csv`](../../data/derived/ampliacion/cache_map_jumps_f8.csv), figura [`cache_map_f8.png`](../../figures/ampliacion/cache_map_f8.png)).

**Conclusión.** El mapa reproduce las capacidades documentadas (192 KiB L1d, 3 MiB L2, 16 MiB L3) y sirve de base para el barrido de línea de la Fase 18.

## II.9 Fase 9 — Heatmaps 2D de coste

**Qué se preguntó.** ¿Cómo se distribuye el coste por W, predictibilidad y tamaño de array?

**Qué salió.** Tres mapas con los datos v2 (`e3_heatmap_f9.csv`): baseline en ns/iter y LFENCE/máscara en % frente a baseline ([`heatmap_baseline_f9.png`](../../figures/ampliacion/heatmap_baseline_f9.png), [`heatmap_lfence_f9.png`](../../figures/ampliacion/heatmap_lfence_f9.png), [`heatmap_mask_f9.png`](../../figures/ampliacion/heatmap_mask_f9.png)).

**Conclusión.** LFENCE domina en todas las condiciones; la máscara es pequeña salvo casos concretos. El patrón W × predictibilidad coincide con el barrido de E3 v2.

## II.10 Fase 10 — Variación térmica de la frecuencia

**Qué se preguntó.** ¿Cuánto varía la frecuencia del núcleo a lo largo de la campaña?

**Qué salió.** 56 instantáneas; rango de medianas 4,274–4,328 GHz, variación 1,27 % ([`thermal_freq_f10.csv`](../../data/derived/ampliacion/thermal_freq_f10.csv), figura [`frecuencia_termica_f10.png`](../../figures/ampliacion/frecuencia_termica_f10.png)).

**Conclusión.** La variación es pequeña, pero suficiente para justificar la frecuencia fija de la Fase 15: las comparaciones en ns deben apoyarse en la frecuencia before/after de cada sesión.

## II.11 Fase 11 — Informe extendido de la parte 1

**Qué se hizo.** Se generó la primera versión de [`resumen.md`](resumen.md), ampliada después en la Fase 20 con la parte 2.

---

# Parte III — Ampliación con privilegios (fases 12–20)

## III.1 Fase 12 — Herramientas disponibles

**Qué se hizo.** Clang 18.1.3, perf 6.8.12 y cpupower 6.8.12 instalados y comprobados; `docs/ampliacion2.md` incorporado. No se midió nada en esta fase.

## III.2 Fase 13 — SLH de Clang: coste y eficacia

**Qué se preguntó.** ¿Dónde queda la defensa automática de Clang (`-mspeculative-load-hardening`) frente a LFENCE y la máscara?

**Qué salió.** Mismo barrido E3 que la Fase 1, sesión `20261221-190211-f13`:

| Variante | 4 KiB mediana % | 64 MiB mediana % | 64 MiB mín–máx % | 64 MiB `inrange` % |
|---|---|---|---|---|
| LFENCE | 125,51 | 209,34 | 8,13–831,94 | 289,76 |
| máscara | 7,00 | 2,15 | −11,15–12,54 | 1,95 |
| SLH | 33,52 | 7,57 | −72,95–115,64 | 2,16 |

([`e3_slh_summary_f13.csv`](../../data/derived/ampliacion/e3_slh_summary_f13.csv), detalle [`e3_slh_f13.csv`](../../data/derived/ampliacion/e3_slh_f13.csv)). En E2, SLH **0/8000** (IC95 0–0,048), igual que LFENCE y máscara; baseline 8000/8000 ([`e2_rates_slh_f13.csv`](../../data/derived/ampliacion/e2_rates_slh_f13.csv)).

**Conclusión.** SLH queda entre LFENCE y la máscara en coste (más cerca de la máscara a 64 MiB) y es tan eficaz como ellas en esta prueba. Cierra el trabajo pendiente de la Fase 6.

## III.3 Fase 14 — Lo que explican los contadores (perf)

**Qué se preguntó.** ¿Por qué cuesta LFENCE, por qué cuesta la máscara y qué distingue a SLH por dentro?

**Qué salió.** Con `perf stat` (1.000.000 iteraciones medidas por variante, 1 bloque × 5 repeticiones de 200.000):

| Variante (64 MiB, W=0) | Ciclos/iter | Instruc./iter | IPC | Fallos pred./iter | Fallos caché/iter | L2 fill/cycle |
|---|---|---|---|---|---|---|
| baseline | 751,13 | 1173,91 | 1,563 | 7,602 | 3,169 | 0,362 |
| LFENCE | 1171,94 | 1173,02 | 1,001 | 7,628 | 3,190 | 0,567 |
| máscara | 740,61 | 1174,25 | 1,586 | 7,605 | 3,038 | 0,362 |
| SLH | 813,65 | 970,03 | 1,192 | 7,599 | 5,672 | 0,395 |

A 4 KiB y W=0: baseline 258,37 ciclos/iter (IPC 0,586), LFENCE 272,49 (0,553), máscara 253,46 (0,602), SLH 340,58 (0,543). Tabla completa en [`perf_counters_f14.csv`](../../data/derived/ampliacion/perf_counters_f14.csv).

**Conclusión.** A 64 MiB LFENCE **baja el IPC de 1,56 a 1,00** sin cambiar los fallos de predicción ni las instrucciones por iteración, y sube L2 fill/cycle de 0,36 a 0,57: es consistente con que serializa los accesos y pierde paralelismo de memoria. La máscara ejecuta algo más de instrucciones pero conserva IPC y contadores de memoria cercanos a baseline. SLH queda en un IPC intermedio (1,19) y añade fallos de caché (5,67 frente a 3,17), lo que explica su coste intermedio. `stalled-cycles-backend` no está soportado en esta CPU; se usan `stalled-cycles-frontend` y `l2_fill_pending.l2_fill_busy`.

## III.4 Fase 15 — Medidas a frecuencia fija

**Qué se preguntó.** ¿Cambian las conclusiones al eliminar la variación de frecuencia?

**Qué salió.** Frecuencia fijada en 2,3 GHz (mediana real 2,254 GHz; rango 2,222–2,257). Los tiempos absolutos casi se duplican respecto a 4,3 GHz libres, pero los sobrecostes relativos se mantienen: LFENCE 4 KiB 126,13→118,05 %, máscara 4 KiB 5,99→0,20 %; LFENCE 64 MiB 202,94→196,31 %, máscara 2,47→5,64 % ([`fixed_vs_free_e3_f15.csv`](../../data/derived/ampliacion/fixed_vs_free_e3_f15.csv), jerarquía [`fixed_vs_free_hierarchy_f15.csv`](../../data/derived/ampliacion/fixed_vs_free_hierarchy_f15.csv)). L1d sigue en 4,08 ciclos TSC = 4,0 ciclos de núcleo.

**Conclusión.** La frecuencia fija elimina la variación térmica, pero **no cambia** el orden de costes ni la conclusión sobre L3; solo cambia la escala en ns.

## III.5 Fase 17 — Páginas grandes garantizadas

**Qué se preguntó.** ¿Se confirma la separación L3/TLB con páginas de 2 MiB reservadas con `sysctl vm.nr_hugepages=256`?

**Qué salió.** `anon_hugepages_kb` máximo 262144 (512 MiB). La meseta de L3 por debajo de 80 ns llega hasta **16,0 MiB**; a 16 MiB hay 113,47 ciclos = 49,43 ns, a 24 MiB 199,41 ciclos = 86,86 ns, a 32 MiB 230,79 = 100,53 ns ([`e1_hierarchy_hugepage_f17.csv`](../../data/derived/ampliacion/e1_hierarchy_hugepage_f17.csv), figura [`e1_hierarchy_hugepage_f17.png`](../../figures/ampliacion/e1_hierarchy_hugepage_f17.png)).

**Conclusión y contradicción con la Fase 3.** Con páginas grandes garantizadas la L3 llega a **16 MiB, no a 32 MiB**. El resultado preliminar de 32 MiB de la Fase 3 (solo `madvise`) queda corregido. Las páginas se liberaron al terminar (`vm.nr_hugepages=0`).

## III.6 Fase 18 — Tamaño de línea y asociatividad

**Qué se preguntó.** ¿Cuál es el tamaño de línea de caché y se puede estimar la asociatividad?

**Qué salió.** Barrido de stride 8–1024 B con array de 128 KiB, 2.000.000 accesos encadenados y 10 repeticiones. Los fallos de L1 pasan de 6,22 % (8 B) a 24,44 % (32 B) y **48,68 % (64 B)**; la latencia sube de 4,107–4,252 ciclos hasta 5,323 en 128 B ([`stride_f18.csv`](../../data/derived/ampliacion/stride_f18.csv), figura [`stride_f18.png`](../../figures/ampliacion/stride_f18.png)). Tamaño de línea detectado: **64 bytes**.

**Conclusión.** Línea de **64 B**, coherente con la arquitectura x86-64. La asociatividad **no se estima**: haría falta un test de conjuntos de conflicto; queda en la hoja de ruta.

## III.7 Fase 19 — E2 afinado a frecuencia fija

**Qué se preguntó.** ¿Cuál es el mejor ancho de banda de E2 con 100 % de acierto y qué errores aparecen al bajar intentos?

**Qué salió.** A frecuencia fija y umbral 138, la confirmación con 200 repeticiones (8000 bytes) da: baseline con `attempts=50, train=5` **8000/8000 (100 %, IC95 99,952–100) y 311,70 bytes/s**; con 100 intentos, 8000/8000 y 158,16 bytes/s; con 10, 7998/8000; con 2, 7985/8000 (99,81 %); con 1 (rápido, 800 bytes), 713/800 (89,1 %). En el barrido de entrenamientos con 100 intentos: 1→0/800, 2→271/800, 3 o más→800/800 ([`e2_tuning_f19.csv`](../../data/derived/ampliacion/e2_tuning_f19.csv), errores por bit [`e2_errors_f19.csv`](../../data/derived/ampliacion/e2_errors_f19.csv)).

**Conclusión.** Mejor ancho de banda con 100 % de acierto en la confirmación: **311,7 bytes/s con attempts=50 y train=5**. Los errores se concentran en los bits 0–6; el bit 7 (siempre 0 en el secreto ASCII) no falló.

## III.8 Fase 16 — Efecto de las mitigaciones del kernel (solo estado ON)

**Qué se preguntó.** ¿Cambian el ataque y el coste con las mitigaciones del kernel activas o desactivadas?

**Qué salió.** Solo se midió el estado **ON** (sesión `20261222-075831-f16on`; volcado: `spectre_v1: Mitigation: usercopy/swapgs barriers and __user pointer sanitization`). E2 con 50 repeticiones (2000 bytes): baseline **2000/2000 = 100 %** (IC95 99,808–100), LFENCE 0/2000 (0 %, IC95 0–0,192), máscara 0/2000 (0 %, IC95 0–0,192) ([`mitigations_e2_f16.csv`](../../data/derived/ampliacion/mitigations_e2_f16.csv)). E3 ON: a 4 KiB, baseline 11,47 ciclos/iter, LFENCE 19,96 y máscara 11,23; a 64 MiB, baseline 69,25, LFENCE 291,63 y máscara 71,08 ([`mitigations_e3_f16.csv`](../../data/derived/ampliacion/mitigations_e3_f16.csv)).

**Conclusión y limitación.** Con las mitigaciones activas el ataque baseline sigue funcionando y las defensas de software lo frenan. **No hay comparación ON/OFF**: el usuario pidió expresamente no hacer la parte OFF («eso no lo vamos a probar, saltatelo»). No se tocó GRUB ni se reinició; el portátil quedó con las mitigaciones activas. Ver [`ROADMAP.md`](../../docs/ROADMAP.md).

## III.9 Fase 20 — Informe extendido v2

**Qué se hizo.** Se reescribió [`resumen.md`](resumen.md) como informe autónomo de 12 secciones (375 líneas, 3832 palabras), con las secciones «Lo que explican los contadores» y «Efecto de las mitigaciones del kernel» y los límites actualizados.

---

## Resumen de límites y contradicciones

- **Contradicción corregida:** la meseta de L3 con hugepages garantizadas es **16 MiB** (Fase 17), no los 32 MiB preliminares de la Fase 3.
- **Sin comparación ON/OFF:** la Fase 16 solo tiene estado ON por decisión del usuario.
- **Asociatividad:** no estimada; solo tamaño de línea (64 B).
- **E2:** usa un único umbral por sesión y un secreto fijo del propio programa; un 0 % observado no prueba invulnerabilidad.
- **Alcance:** solo Spectre V1 contra el secreto del propio programa; sin ataques entre procesos, al kernel ni otras variantes.

---

# Parte IV — Ampliación 3 (fases 21–30)

## IV.1 Fase 21 — Integración continua y Fase 22 — Dashboard

**Qué se preguntó.** ¿Se puede comprobar el repositorio automáticamente y ver todos los resultados en un único sitio?

**Qué salió.** Se añadió `.github/workflows/ci.yml` (Ubuntu, Python 3.12, GCC y Clang, `make`, `make test`, `make validate`) y el badge en el README. El dashboard `report/ampliacion/dashboard.html` (736 KiB, CSS/JS embebidos y figuras en base64, sin recursos de red) se genera desde los CSV con `analysis/build_dashboard.py`.

**Conclusión.** El repositorio tiene una comprobación automática y un panel autocontenido para abrir en local sin servidor.

## IV.2 Fase 23 — Secreto binario aleatorio

**Qué se preguntó.** ¿El bit 7 del secreto ASCII (siempre 0) no falla porque el ataque no puede con él o porque siempre vale 0?

**Qué salió.** La opción `--secret random --secret-seed N` rellena los 40 bytes con valores 0–255. Con umbral 138 y 50 repeticiones: con 10 intentos, ASCII da 1988/2000 (99,40 %, 12 errores) y el binario 1996/2000 (99,80 %, 4 errores); con 50 y 100 intentos ambos alcanzan 2000/2000 (100 %). En el binario aparece **1 error en el bit 7** (en ASCII, 0).

**Conclusión.** El bit 7 no fallaba por una limitación del ataque, sino porque el secreto ASCII lo tiene siempre a cero. El ataque funciona con un secreto binario completo.

## IV.3 Fase 24 — Cuarta defensa: SSV de GCC

**Qué se preguntó.** ¿Dónde queda `__builtin_speculation_safe_value` (SSV) de GCC frente a LFENCE, máscara y SLH?

**Qué salió.** GCC 13 traduce el builtin a una secuencia con `lfence`. En E3 (sesión `20261222-085056-f24`): SSV cuesta 104,26 % a 4 KiB y 204,53 % a 64 MiB; LFENCE 118,07 % y 205,00 %; máscara −0,37 % y 4,77 %. En E2, SSV 0/8000 (IC95 0–0,048), igual que las otras defensas; baseline 8000/8000.

**Conclusión.** SSV se comporta como LFENCE en coste y eficacia en esta CPU; es una barrera, no una máscara.En la comparación comparativa queda junto a LFENCE, lejos de la máscara.

## IV.4 Fase 25 — Otros canales laterales

**Qué se preguntó.** ¿El ataque depende solo de Flush+Reload?

**Qué salió.** Flush+Flush (detectando tiempo de `clflush`, umbral 276) y Flush+Reload (umbral 138) con 20 repeticiones de 40 bytes y 100 intentos:

| Variante | Flush+Reload | Flush+Flush |
|---|---|---|
| baseline | 800/800 (100 %, 193,00 B/s) | 750/800 (93,75 %, 189,59 B/s) |
| LFENCE / máscara / SLH / SSV | 0/800 (0 %) | 0/800 (0 %) |

**Conclusión.** El ataque no depende de una sola técnica: Flush+Flush recupera el secreto con pérdida pequeña, y las cuatro defensas bloquean ambos canales en esta muestra. **Prime+Probe no se midió**: requiere construir conjuntos de evicción con direcciones físicas o páginas grandes y, con el `array2` de stride 512 B, las 256 líneas candidatas caen en solo 8 conjuntos de L1d.

## IV.5 Fase 26 — Energía RAPL

**Qué se preguntó.** ¿Cuánta energía consume cada variante?

**Qué salió.** `perf list` muestra `power/energy-pkg/` y existe `/sys/class/powercap/intel-rapl:0`, pero `perf stat -e power/energy-pkg/` devuelve `<not supported>` en esta CPU AMD (sesión `20261222-090530-f26`).

**Conclusión.** RAPL no está disponible en esta máquina; no se instalan drivers y no se reportan julios. Queda documentado como trabajo abierto si se dispone de otra CPU.

## IV.6 Fase 27 — Ventana de especulación

**Qué se preguntó.** ¿Cuántas operaciones caben en la ventana transitoria entre el chequeo de límites y el acceso que filtra?

**Qué salió.** Añadiendo `N` operaciones `add` en ensamblador (`--delay N`) en la rama baseline de `victim_function`, con 20 repeticiones de 40 bytes y 100 intentos: para N=0, 4, 8, 16 y 32 la tasa es 800/800 (100 %); para N=64, 128 y 256 es 0/800 (0 %). Derivado `spec_window_f27.csv` y figura `spec_window_f27.png`.

**Conclusión.** La ventana alcanza aproximadamente **entre 32 y 64 operaciones** de retardo en este montaje; el salto es brusco con la resolución del barrido y no se ha calibrado en ciclos exactos.

## IV.7 Fase 28 — SMT on vs off

**Qué se preguntó.** ¿Cambia el coste de las defensas al desactivar SMT en caliente?

**Qué salió.** Con SMT off (`echo off`, sesión `20261222-091055-f28`) frente a SMT on (`20261222-085056-f24`): a 4 KiB LFENCE 118,07 % → 118,68 % (+0,62 pp) y máscara −0,37 % → 0,47 % (+0,84 pp); a 64 MiB LFENCE 205,00 % → 210,99 % (+5,99 pp) y máscara 4,77 % → 2,43 % (−2,34 pp). SMT se restauró a `on` y se verificó.

**Conclusión.** SMT cambia algo el coste absoluto, sobre todo LFENCE a 64 MiB, pero no altera la conclusión cualitativa: LFENCE sigue siendo la defensa más cara.

## IV.8 Fase 29 — Asociatividad de caché

**Qué se preguntó.** ¿Cuántas vías tienen L1d, L2 y L3?

**Qué salió.** El prototipo `src/e1_assoc.c` midió candidatos con strides de 4 KiB, 64 KiB y 1 MiB, pero las medianas de `probe_cycles` quedaron planas en torno a 46 ciclos para todas las vías, sin escalón (sesión `20261222-091430-f29`; derivado `assoc_f29.csv` y figura `assoc_f29.png`).

**Conclusión.** **No se pudo estimar la asociatividad** con este prototipo: no se construyó un conjunto de evicción efectivo o la medida no distingue la expulsión. No se afirma ningún número de vías; el código, los datos y la figura quedan como intento reproducible y trabajo abierto.

## IV.9 Fase 30 — Paper y reproducibilidad en Docker

**Qué se hizo.** Se creó `report/ampliacion/paper/paper.tex` (clase `article`, 3 páginas) y se compiló a `report/ampliacion/paper/paper.pdf`, sin tocar la memoria entregada. Se añadieron `Dockerfile`, `docs/REPRODUCIR.md` y `scripts/reproduce_analysis.sh`: la imagen Docker instala las dependencias de compilación y Python y reejecuta análisis sobre los datos guardados (no mide hardware).

**Conclusión.** El dossier, el paper y el dashboard son los tres formatos de consulta de resultados; el entorno Docker permite reproducir análisis sin privilegios.
