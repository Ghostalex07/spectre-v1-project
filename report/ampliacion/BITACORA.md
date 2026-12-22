# Bitácora de la ampliación

2026-12-21T18:40:55+01:00 fase 0: preparación
2026-12-21T18:40:56+01:00 entorno recogido para ampliacion-thermal
2026-12-21T18:40:56+01:00 snapshot frecuencia fase0
2026-12-21T18:40:56+01:00 fase 0: make y make test iniciales
2026-12-21T18:40:57+01:00 gate: make test
2026-12-21T18:40:57+01:00 gate: make validate
2026-12-21T18:40:58+01:00 gate OK
2026-12-21T18:40:58+01:00 commit fase 0
2026-12-21T18:41:01+01:00 fase 0 OK: preparación, guion maestro y aviso en AGENTS
2026-12-21T18:41:01+01:00 fase 1: E3 v2 (3 sesiones)
2026-12-21T18:41:01+01:00 entorno recogido para 20261221-174101-e3v2
2026-12-21T18:41:02+01:00 snapshot frecuencia f1_20261221-174101-e3v2_before
2026-12-21T18:42:15+01:00 snapshot frecuencia f1_20261221-174101-e3v2_after
2026-12-21T18:42:15+01:00 sesión E3 v2 válida: 20261221-174101-e3v2
2026-12-21T18:42:15+01:00 entorno recogido para 20261221-174215-e3v2
2026-12-21T18:42:16+01:00 snapshot frecuencia f1_20261221-174215-e3v2_before
2026-12-21T18:43:28+01:00 snapshot frecuencia f1_20261221-174215-e3v2_after
2026-12-21T18:43:28+01:00 sesión E3 v2 válida: 20261221-174215-e3v2
2026-12-21T18:43:29+01:00 entorno recogido para 20261221-174328-e3v2
2026-12-21T18:43:29+01:00 snapshot frecuencia f1_20261221-174328-e3v2_before
2026-12-21T18:44:43+01:00 snapshot frecuencia f1_20261221-174328-e3v2_after
2026-12-21T18:44:43+01:00 sesión E3 v2 válida: 20261221-174328-e3v2
2026-12-21T18:44:43+01:00 INICIO análisis fase 1 :: python3 analysis/ampliacion.py phase1
2026-12-21T18:44:44+01:00 OK análisis fase 1
2026-12-21T18:44:44+01:00 gate: make test
2026-12-21T18:44:45+01:00 gate: make validate
2026-12-21T18:44:45+01:00 gate OK
2026-12-21T18:44:45+01:00 commit fase 1
2026-12-21T18:44:48+01:00 fase 1 OK: E3 v2 en tres sesiones, comparativa con v1
2026-12-21T18:44:48+01:00 fase 2: frecuencia real del núcleo
2026-12-21T18:44:48+01:00 entorno recogido para 20261221-174448-f2
2026-12-21T18:44:48+01:00 entorno recogido para 2026-12-21T18:44:48+01:00 entorno recogido para 20261221-174448-f2
20261221-174448-f2
2026-12-21T18:44:49+01:00 snapshot frecuencia f2_2026-12-21T18:44:48+01:00 entorno recogido para 20261221-174448-f2
20261221-174448-f2_before
2026-12-21T18:46:17+01:00 snapshot frecuencia f2_2026-12-21T18:44:48+01:00 entorno recogido para 20261221-174448-f2
20261221-174448-f2_end
2026-12-21T18:46:17+01:00 INICIO análisis fase 2 :: python3 analysis/ampliacion.py phase2
2026-12-21T18:46:33+01:00 corrección: ensure_env ya no contamina SESSION_ID; se reinicia fase 2
2026-12-21T18:46:38+01:00 fase 2: frecuencia real del núcleo
2026-12-21T18:46:38+01:00 entorno recogido para 20261221-174638-f2
2026-12-21T18:46:39+01:00 snapshot frecuencia f2_20261221-174638-f2_before
2026-12-21T18:48:03+01:00 snapshot frecuencia f2_20261221-174638-f2_end
2026-12-21T18:48:03+01:00 INICIO análisis fase 2 :: python3 analysis/ampliacion.py phase2
2026-12-21T18:48:03+01:00 OK análisis fase 2
2026-12-21T18:48:03+01:00 gate: make test
2026-12-21T18:48:04+01:00 gate: make validate
2026-12-21T18:48:04+01:00 gate OK
2026-12-21T18:48:04+01:00 commit fase 2
2026-12-21T18:48:07+01:00 fase 2 OK: frecuencia real del núcleo y recálculo de L1d
2026-12-21T18:48:07+01:00 fase 3: L3 frente a TLB con páginas grandes
2026-12-21T18:48:07+01:00 entorno recogido para 20261221-174807-f3
2026-12-21T18:48:08+01:00 snapshot frecuencia f3_20261221-174807-f3_before
2026-12-21T18:50:42+01:00 snapshot frecuencia f3_20261221-174807-f3_after
2026-12-21T18:50:42+01:00 INICIO análisis fase 3 :: python3 analysis/ampliacion.py phase3
2026-12-21T18:50:42+01:00 OK análisis fase 3
2026-12-21T18:50:42+01:00 gate: make test
2026-12-21T18:50:43+01:00 gate: make validate
2026-12-21T18:50:43+01:00 gate OK
2026-12-21T18:50:43+01:00 commit fase 3
2026-12-21T18:50:46+01:00 fase 3 OK: L3 frente a TLB con páginas grandes
2026-12-21T18:50:46+01:00 fase 4: E2 real, tasa y ancho de banda
2026-12-21T18:50:46+01:00 entorno recogido para 20261221-175046-f4
2026-12-21T18:50:47+01:00 snapshot frecuencia f4_20261221-175046-f4_before
2026-12-21T18:50:48+01:00 umbral calibrado fase 4: T=138
2026-12-21T18:50:49+01:00 snapshot frecuencia f4_baseline_before
2026-12-21T18:56:45+01:00 fase 4: E2 real, tasa y ancho de banda
2026-12-21T18:56:45+01:00 snapshot frecuencia f4_20261221-175046-f4_before
2026-12-21T18:56:47+01:00 umbral calibrado fase 4: T=138
2026-12-21T18:56:47+01:00 snapshot frecuencia f4_baseline_before
2026-12-21T19:03:09+01:00 E2 fase4 baseline T=138 elapsed=381.391s
2026-12-21T19:03:09+01:00 snapshot frecuencia f4_baseline_after
2026-12-21T19:03:10+01:00 snapshot frecuencia f4_lfence_before
2026-12-21T19:09:30+01:00 E2 fase4 lfence T=138 elapsed=379.730s
2026-12-21T19:09:30+01:00 snapshot frecuencia f4_lfence_after
2026-12-21T19:09:31+01:00 snapshot frecuencia f4_mask_before
2026-12-21T19:15:47+01:00 E2 fase4 mask T=138 elapsed=376.650s
2026-12-21T19:15:48+01:00 snapshot frecuencia f4_mask_after
2026-12-21T19:15:48+01:00 INICIO análisis fase 4 :: python3 analysis/ampliacion.py phase4
2026-12-21T19:15:48+01:00 OK análisis fase 4
2026-12-21T19:15:48+01:00 gate: make test
2026-12-21T19:15:49+01:00 gate: make validate
2026-12-21T19:15:49+01:00 gate OK
2026-12-21T19:15:49+01:00 commit fase 4
2026-12-21T19:15:52+01:00 fase 4 OK: E2 real: tasas, IC95 y ancho de banda
2026-12-21T19:15:52+01:00 fase 5: E2 según entrenamiento y umbral
2026-12-21T19:15:53+01:00 snapshot frecuencia f5_train1_before
2026-12-21T19:15:53+01:00 E2 fase5 train=1 T=138
 elapsed=0.014s
2026-12-21T19:15:53+01:00 snapshot frecuencia f5_train1_after
2026-12-21T19:15:54+01:00 snapshot frecuencia f5_train2_before
2026-12-21T19:15:54+01:00 E2 fase5 train=2 T=138
 elapsed=0.014s
2026-12-21T19:15:55+01:00 snapshot frecuencia f5_train2_after
2026-12-21T19:15:55+01:00 snapshot frecuencia f5_train3_before
2026-12-21T19:15:55+01:00 E2 fase5 train=3 T=138
 elapsed=0.015s
2026-12-21T19:15:56+01:00 snapshot frecuencia f5_train3_after
2026-12-21T19:15:56+01:00 snapshot frecuencia f5_train5_before
2026-12-21T19:15:56+01:00 E2 fase5 train=5 T=138
 elapsed=0.014s
2026-12-21T19:15:57+01:00 snapshot frecuencia f5_train5_after
2026-12-21T19:15:58+01:00 snapshot frecuencia f5_train8_before
2026-12-21T19:15:58+01:00 E2 fase5 train=8 T=138
 elapsed=0.015s
2026-12-21T19:15:58+01:00 snapshot frecuencia f5_train8_after
2026-12-21T19:15:59+01:00 snapshot frecuencia f5_train16_before
2026-12-21T19:15:59+01:00 E2 fase5 train=16 T=138
 elapsed=0.015s
2026-12-21T19:15:59+01:00 snapshot frecuencia f5_train16_after
2026-12-21T19:16:00+01:00 snapshot frecuencia f5_train32_before
2026-12-21T19:16:00+01:00 E2 fase5 train=32 T=138
 elapsed=0.014s
2026-12-21T19:16:01+01:00 snapshot frecuencia f5_train32_after
2026-12-21T19:16:01+01:00 INICIO análisis fase 5 :: python3 analysis/ampliacion.py phase5
2026-12-21T19:16:02+01:00 OK análisis fase 5
2026-12-21T19:16:02+01:00 gate: make test
2026-12-21T19:16:02+01:00 gate: make validate
2026-12-21T19:16:02+01:00 gate OK
2026-12-21T19:16:02+01:00 commit fase 5
2026-12-21T19:16:05+01:00 fase 5 OK: E2: barrido de entrenamientos y modelo de umbral
2026-12-21T19:16:05+01:00 fase 6: SLH con Clang
2026-12-21T19:16:05+01:00 Clang no disponible: se salta SLH
2026-12-21T19:16:05+01:00 INICIO análisis fase 6 :: python3 analysis/ampliacion.py phase6
2026-12-21T19:16:05+01:00 OK análisis fase 6
2026-12-21T19:16:05+01:00 gate: make test
2026-12-21T19:16:06+01:00 gate: make validate
2026-12-21T19:16:06+01:00 gate OK
2026-12-21T19:16:06+01:00 commit fase 6
2026-12-21T19:16:08+01:00 fase 6 OK: SLH/Clang: disponibilidad documentada
2026-12-21T19:16:08+01:00 fase 7: estudio de compilador
2026-12-21T19:16:09+01:00 entorno recogido para 20261221-181608-f7
2026-12-21T19:16:09+01:00 snapshot frecuencia f7_20261221-181608-f7_before
2026-12-21T19:16:11+01:00 compilado y medido E3 gcc -O0
2026-12-21T19:16:13+01:00 compilado y medido E3 gcc -O2
2026-12-21T19:16:14+01:00 compilado y medido E3 gcc -O3
2026-12-21T19:16:15+01:00 snapshot frecuencia f7_20261221-181608-f7_after
2026-12-21T19:16:15+01:00 INICIO análisis fase 7 :: python3 analysis/ampliacion.py phase7
2026-12-21T19:16:15+01:00 OK análisis fase 7
2026-12-21T19:16:15+01:00 gate: make test
2026-12-21T19:16:16+01:00 gate: make validate
2026-12-21T19:16:16+01:00 gate OK
2026-12-21T19:16:16+01:00 commit fase 7
2026-12-21T19:16:19+01:00 fase 7 OK: estudio de compilador gcc -O0/-O2/-O3
2026-12-21T19:16:19+01:00 fase 8: mapa fino de caché
2026-12-21T19:16:19+01:00 entorno recogido para 20261221-181619-f8
2026-12-21T19:16:20+01:00 snapshot frecuencia f8_20261221-181619-f8_before
2026-12-21T19:16:54+01:00 snapshot frecuencia f8_20261221-181619-f8_after
2026-12-21T19:16:54+01:00 INICIO análisis fase 8 :: python3 analysis/ampliacion.py phase8
2026-12-21T19:16:55+01:00 OK análisis fase 8
2026-12-21T19:16:55+01:00 gate: make test
2026-12-21T19:16:55+01:00 gate: make validate
2026-12-21T19:16:55+01:00 gate OK
2026-12-21T19:16:55+01:00 commit fase 8
2026-12-21T19:16:58+01:00 fase 8 OK: mapa fino de caché y detección de saltos
2026-12-21T19:16:58+01:00 fase 9: heatmaps 2D de coste
2026-12-21T19:16:58+01:00 INICIO análisis fase 9 :: python3 analysis/ampliacion.py phase9
2026-12-21T19:16:59+01:00 OK análisis fase 9
2026-12-21T19:16:59+01:00 gate: make test
2026-12-21T19:17:00+01:00 gate: make validate
2026-12-21T19:17:00+01:00 gate OK
2026-12-21T19:17:00+01:00 commit fase 9
2026-12-21T19:17:03+01:00 fase 9 OK: heatmaps 2D de coste E3 v2
2026-12-21T19:17:03+01:00 fase 10: térmico
2026-12-21T19:17:03+01:00 snapshot frecuencia f10_end
2026-12-21T19:17:03+01:00 INICIO análisis fase 10 :: python3 analysis/ampliacion.py phase10
2026-12-21T19:17:04+01:00 OK análisis fase 10
2026-12-21T19:17:04+01:00 gate: make test
2026-12-21T19:17:04+01:00 gate: make validate
2026-12-21T19:17:04+01:00 gate OK
2026-12-21T19:17:04+01:00 commit fase 10
2026-12-21T19:17:07+01:00 fase 10 OK: frecuencia durante la campaña y variación térmica
2026-12-21T19:17:07+01:00 fase 11: informe extendido
2026-12-21T19:17:07+01:00 INICIO análisis fase 11 :: python3 analysis/ampliacion.py phase11
2026-12-21T19:17:07+01:00 OK análisis fase 11
2026-12-21T19:17:07+01:00 gate: make test
2026-12-21T19:17:08+01:00 gate: make validate
2026-12-21T19:17:08+01:00 gate OK
2026-12-21T19:17:08+01:00 commit fase 11
2026-12-21T19:17:10+01:00 fase 11 OK: informe extendido de la ampliación
2026-12-21T19:17:10+01:00 AMPLIACIÓN COMPLETADA: fases 0 a 11
2026-12-21T19:18:15+01:00 corrección: umbral de fase 5 sin CR, textos de fases 1/3/8 y detección de saltos; se reanudan 5, 10 y 11
2026-12-21T19:18:25+01:00 fase 5: E2 según entrenamiento y umbral
2026-12-21T19:18:26+01:00 snapshot frecuencia f5_train1_before
2026-12-21T19:21:18+01:00 E2 fase5 train=1 T=138 elapsed=172.717s
2026-12-21T19:21:19+01:00 snapshot frecuencia f5_train1_after
2026-12-21T19:21:20+01:00 snapshot frecuencia f5_train2_before
2026-12-21T19:24:15+01:00 E2 fase5 train=2 T=138 elapsed=175.785s
2026-12-21T19:24:16+01:00 snapshot frecuencia f5_train2_after
2026-12-21T19:24:17+01:00 snapshot frecuencia f5_train3_before
2026-12-21T19:27:18+01:00 E2 fase5 train=3 T=138 elapsed=181.319s
2026-12-21T19:27:18+01:00 snapshot frecuencia f5_train3_after
2026-12-21T19:27:19+01:00 snapshot frecuencia f5_train5_before
2026-12-21T19:30:27+01:00 E2 fase5 train=5 T=138 elapsed=187.713s
2026-12-21T19:30:27+01:00 snapshot frecuencia f5_train5_after
2026-12-21T19:30:28+01:00 snapshot frecuencia f5_train8_before
2026-12-21T19:33:48+01:00 E2 fase5 train=8 T=138 elapsed=199.750s
2026-12-21T19:33:48+01:00 snapshot frecuencia f5_train8_after
2026-12-21T19:33:49+01:00 snapshot frecuencia f5_train16_before
2026-12-21T19:37:45+01:00 E2 fase5 train=16 T=138 elapsed=236.280s
2026-12-21T19:37:46+01:00 snapshot frecuencia f5_train16_after
2026-12-21T19:37:46+01:00 snapshot frecuencia f5_train32_before
2026-12-21T19:43:06+01:00 E2 fase5 train=32 T=138 elapsed=319.995s
2026-12-21T19:43:07+01:00 snapshot frecuencia f5_train32_after
2026-12-21T19:43:07+01:00 INICIO análisis fase 5 :: python3 analysis/ampliacion.py phase5
2026-12-21T19:43:08+01:00 OK análisis fase 5
2026-12-21T19:43:08+01:00 gate: make test
2026-12-21T19:43:09+01:00 gate: make validate
2026-12-21T19:43:09+01:00 gate OK
2026-12-21T19:43:09+01:00 commit fase 5
2026-12-21T19:43:12+01:00 fase 5 OK: E2: barrido de entrenamientos y modelo de umbral
2026-12-21T19:43:12+01:00 fase 10: térmico
2026-12-21T19:43:12+01:00 snapshot frecuencia f10_end
2026-12-21T19:43:12+01:00 INICIO análisis fase 10 :: python3 analysis/ampliacion.py phase10
2026-12-21T19:43:13+01:00 OK análisis fase 10
2026-12-21T19:43:13+01:00 gate: make test
2026-12-21T19:43:14+01:00 gate: make validate
2026-12-21T19:43:14+01:00 gate OK
2026-12-21T19:43:14+01:00 commit fase 10
2026-12-21T19:43:16+01:00 fase 10 OK: frecuencia durante la campaña y variación térmica
2026-12-21T19:43:16+01:00 fase 11: informe extendido
2026-12-21T19:43:16+01:00 INICIO análisis fase 11 :: python3 analysis/ampliacion.py phase11
2026-12-21T19:43:16+01:00 OK análisis fase 11
2026-12-21T19:43:16+01:00 gate: make test
2026-12-21T19:43:17+01:00 gate: make validate
2026-12-21T19:43:17+01:00 gate OK
2026-12-21T19:43:17+01:00 commit fase 11
2026-12-21T19:43:20+01:00 fase 11 OK: informe extendido de la ampliación
2026-12-21T19:43:20+01:00 AMPLIACIÓN COMPLETADA: fases 0 a 11

## Resumen final en palabras sencillas

Se completaron las fases 0 a 11 en la rama `ampliacion`, sin tocar `main`, las etiquetas `entrega-*`, `report/latex`, `report/entrega` ni `report/presentacion`.

- **Fases 0–5, 7–11:** hechas y con resultados en `report/ampliacion/resultados.md` y en `report/ampliacion/resumen.md`.
- **Fase 6 (SLH/Clang):** no se pudo medir porque Clang no está instalado; se documentó como pendiente y se siguió.
- **E3 v2:** tres sesiones válidas. Con 64 MiB, LFENCE cuesta de mediana 202.9 % (rango 10.4–836.6 %) y la máscara 2.5 % (rango −10.6–10.2 %); a 4 KiB no hay cambio sistemático frente a v1.
- **Frecuencia y L1d:** frecuencia real del núcleo 4.309–4.325 GHz; L1d queda en 4.02 ciclos de núcleo, así que el supuesto de 4 ciclos se confirma. La variación térmica durante la campaña fue pequeña (1.27 % entre medianas de las 56 instantáneas).
- **Huge pages:** con páginas grandes la meseta de L3 llega hasta 32 MiB por debajo de 80 ns; `anon_hugepages_kb` fue positivo.
- **E2:** con umbral 138, baseline acierta 8000/8000 (100 %, IC95 99.952–100) y LFENCE y máscara 0/8000 (0 %, IC95 0–0.048); baseline recupera unos 20.98 bytes correctos/s. El 0 % no demuestra invulnerabilidad.
- **Entrenamientos:** con 1 entrenamiento la tasa es 0 %, con 2 sube a 35.1 % y desde 3 es 100 % (con umbral 138).
- **Compilador:** gcc −O0/−O2/−O3 conserva la máscara; el sobrecoste mediano baja de 6.73 % (−O0) a 1.10 % (−O2) y ronda 0 % en −O3.
- **Mapa de caché:** saltos detectados en 32→40 KiB (L1d), 512→640 KiB (L2) y 16384→20480 KiB (L3). El barrido de `stride` no se hizo.
- **Heatmaps:** tres figuras generadas para baseline, LFENCE y máscara.

**Pendiente / a revisar por el usuario:** revisar los textos y figuras nuevas; decidir si se mide SLH cuando haya Clang y si se hace el barrido de `stride`; revisar que la campaña E2 usa un único umbral y pocas repeticiones; y decidir si esta rama se integra o se queda como está (no se ha fusionado con `main`).

2026-12-21 fase 12 OK: clang 18.1.3, perf 6.8.12 y cpupower instalados; docs/ampliacion2.md movido
2026-12-21T20:13:40+01:00 fase 13 OK: SLH cuesta mediana 33.5 % a 4 KiB y 7.6 % a 64 MiB; E2 0/8000 con IC95 0-0.048; sesion 20261221-190211-f13
2026-12-21T20:14:11+01:00 fase 14 OK: 16 medidas perf; LFENCE baja IPC 1.56 a 1.00 a 64 MiB con L2 fill/cycle 0.36 a 0.57; sesion 20261221-191352-f14
2026-12-21T20:19:06+01:00 fase 15: frecuencia fija 2,3 GHz; E1 jerárquico y E3 medidos; comparación libre vs fija sin cambio de orden ni de conclusiones
2026-12-22T08:35:43+01:00 fase 17: páginas grandes garantizadas con vm.nr_hugepages=256 (512 MiB); anon_hugepages_kb=262144; meseta L3 <80 ns hasta 16.0 MiB (Fase 3 daba 32.0 MiB, discrepancia documentada); liberado vm.nr_hugepages=0 y verificado HugePages_Total=0
2026-12-22T08:50:19+01:00 fase 18: barrido de stride 8-1024 B con array 128 KiB; fallos L1-dcache (perf) 6.22/12.28/24.44/48.68 % y meseta ~48.7 %; tamaño de línea detectado 64 B; asociatividad no estimada
2026-12-22T08:58:06+01:00 fase 19 OK: E2 afinado a frecuencia fija; mejor ancho de banda 311.6964 bytes/s con attempts=50, train=5 (8000/8000, IC95 99.952-100); errores en bits 0-6 con menos intentos. Sistema restaurado: perf_event_paranoid=4, governor=powersave min=400000 max=4388000.
2026-12-22T09:08:00+01:00 fase 16 OK: mitigaciones ON medidas en sesión 20261222-075831-f16on (spectre_v1 mitigado; E2 baseline 2000/2000, lfence 0/2000, mask 0/2000; E3 v2 completo). La medición OFF no se realizó por decisión del usuario («eso no lo vamos a probar, saltatelo»); no se tocó GRUB ni se reinició. El portátil queda con mitigaciones activas.
2026-12-22T09:13:11+01:00 fase 20 OK: informe extendido v2 reescrito (report/ampliacion/resumen.md, 375 líneas, 3832 palabras, secciones de contadores y mitigaciones ON); cierre de la parte 2

## Resumen final de la parte 2 (palabras sencillas)

Se completaron las fases 12–20 menos la comparación OFF de la fase 16, que el usuario pidió saltar expresamente; no se tocó GRUB ni se reinició. Todo quedó en la rama `ampliacion`, sin tocar `main` ni las etiquetas `entrega-*`.

- **Fase 12 (instalar):** Clang 18.1.3, perf 6.8.12 y cpupower disponibles.
- **Fase 13 (SLH):** con Clang, SLH cuesta de mediana 33.5 % a 4 KiB y 7.6 % a 64 MiB (LFENCE 125.5 % y 209.3 %; máscara 7.0 % y 2.2 %). En E2, baseline recupera 8000/8000 bytes y LFENCE, máscara y SLH 0/8000 (IC95 0–0.048). SLH queda entre LFENCE y la máscara en coste y es tan eficaz como ellas en esta prueba.
- **Fase 14 (perf):** a 64 MiB, LFENCE baja el IPC de 1.56 a 1.00 y sube L2 fills/ciclo de 0.36 a 0.57; la máscara mantiene IPC 1.59 con más instrucciones; SLH IPC 1.19 y más fallos de caché. `stalled-cycles-backend` no está soportado.
- **Fase 15 (frecuencia fija):** a 2.25 GHz estables las latencias absolutas casi se duplican respecto a 4.3 GHz libres, pero los sobrecostes relativos y las conclusiones de L3 no cambian.
- **Fase 17 (hugepages garantizadas):** con 256 páginas de 2 MiB, la meseta de L3 por debajo de 80 ns llega hasta 16 MiB (el script de la fase 3 daba 32 MiB; discrepancia documentada). Liberadas a 0.
- **Fase 18 (línea de caché):** barrido de stride de 8 a 1024 B con array de 128 KiB; los fallos L1 pasan de 24.4 % a 48.7 % entre 32 y 64 B; tamaño detectado 64 B. Asociatividad no estimada.
- **Fase 19 (E2 afinado):** a frecuencia fija, 311.7 bytes/s con attempts=50 y train=5 (8000/8000); con menos intentos aparecen errores en bits 0–6 (bit 7 nunca falló); el bit 7 del secreto ASCII es siempre 0.
- **Fase 16 (mitigaciones):** solo estado ON medido: `spectre_v1` mitigado; E2 baseline 2000/2000 y LFENCE/máscara 0/2000; E3 completo. OFF no se midió porque el usuario lo pidió saltar; no hay comparación ON/OFF. El portátil tiene las mitigaciones activas.
- **Fase 20 (informe):** `report/ampliacion/resumen.md` reescrito (12 secciones, figuras, tablas y límites).

**Sistema restaurado:** `kernel.perf_event_paranoid=4`, governor `powersave`, min 400000, max 4388000, `vm.nr_hugepages=0`, mitigaciones activas. Para cambiar perf manualmente: `sudo sysctl kernel.perf_event_paranoid=4`.

**A revisar por el usuario:** revisar los resultados y el informe; decidir si se integra la rama; si se quiere la comparación OFF, requiere editar GRUB y reiniciar; la asociatividad de caché queda pendiente.
2026-12-22T09:42:34+01:00 fase 21 OK: CI de GitHub (.github/workflows/ci.yml), badge en README, YAML y make test validados
2026-12-22T09:43:19+01:00 fase 22 OK: dashboard.html autocontenido generado con analysis/build_dashboard.py (736 KiB, PNG embebidos, sin red); test test_build_dashboard OK
2026-12-22T09:46:03+01:00 fase 23 OK: --secret ascii|random y --secret-seed en E2; test test_secret_binary; sesión 20261222-084457-f23; ASCII vs binario a attempts=10/50/100; bit 7 falla con secreto binario (1 error) y nunca con ASCII; 100 % con attempts>=50.
2026-12-22T10:00:25+01:00 fase 24 OK: defensa SSV (__builtin_speculation_safe_value, GCC la materializa en lfence): E3 4 KiB 104.26 % y 64 MiB 204.53 % (cerca de LFENCE); E2 0/8000 IC95 0-0.048; sesión 20261222-085056-f24. Nota: el runner de f24 falló al final por DELAY no definido tras editar el script mientras corría, pero las medidas estaban completas.
2026-12-22T10:03:32+01:00 fase 25 OK: Flush+Flush medido (baseline 750/800=93.75 %, defensas 0/800) junto a Flush+Reload (baseline 800/800); Prime+Probe no viable/documentado
2026-12-22T10:07:43+01:00 fase 26 OK: RAPL no disponible (perf stat power/energy-pkg <not supported>); documentado y saltado; perf_event_paranoid restaurado a 4
2026-12-22T10:09:59+01:00 fase 27 OK: ventana de especulación medida con --delay 0..256; tasa 100% hasta 32 operaciones add y 0% desde 64; derivado spec_window_f27.csv y figura spec_window_f27.png; sesion 20261222-090813-f27
2026-12-22T10:13:59+01:00 fase 28 OK: SMT on vs off en E3; SMT restaurado a on y verificado; sesion 20261222-091055-f28
2026-12-22T10:16:01+01:00 fase 29 OK: intento de asociatividad con e1_assoc en sesion 20261222-091430-f29; resultado plano (~46 ciclos), no se estima asociatividad; derivado assoc_f29.csv, figura assoc_f29.png
2026-12-22T10:22:11+01:00 fase 30 OK: paper LaTeX (3 paginas), Dockerfile con systemd construido y probado (121 tests OK, 1 skip), docs/REPRODUCIR.md, reproduce_analysis.sh y DOSSIER con Parte IV; cierre de la ampliacion3

2026-12-22: todo el trabajo de las partes 1, 2 y 3 quedó integrado en `main` mediante los commits de fusión `f276956` y `0d5660b`, sin mover las etiquetas `entrega-*`.
