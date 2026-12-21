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
2026-12-21T19:15:53+01:00 E2 fase5 train=1 T=138 elapsed=0.014s
2026-12-21T19:15:53+01:00 snapshot frecuencia f5_train1_after
2026-12-21T19:15:54+01:00 snapshot frecuencia f5_train2_before
2026-12-21T19:15:54+01:00 E2 fase5 train=2 T=138 elapsed=0.014s
2026-12-21T19:15:55+01:00 snapshot frecuencia f5_train2_after
2026-12-21T19:15:55+01:00 snapshot frecuencia f5_train3_before
2026-12-21T19:15:55+01:00 E2 fase5 train=3 T=138 elapsed=0.015s
2026-12-21T19:15:56+01:00 snapshot frecuencia f5_train3_after
2026-12-21T19:15:56+01:00 snapshot frecuencia f5_train5_before
2026-12-21T19:15:56+01:00 E2 fase5 train=5 T=138 elapsed=0.014s
2026-12-21T19:15:57+01:00 snapshot frecuencia f5_train5_after
2026-12-21T19:15:58+01:00 snapshot frecuencia f5_train8_before
2026-12-21T19:15:58+01:00 E2 fase5 train=8 T=138 elapsed=0.015s
2026-12-21T19:15:58+01:00 snapshot frecuencia f5_train8_after
2026-12-21T19:15:59+01:00 snapshot frecuencia f5_train16_before
2026-12-21T19:15:59+01:00 E2 fase5 train=16 T=138 elapsed=0.015s
2026-12-21T19:15:59+01:00 snapshot frecuencia f5_train16_after
2026-12-21T19:16:00+01:00 snapshot frecuencia f5_train32_before
2026-12-21T19:16:00+01:00 E2 fase5 train=32 T=138 elapsed=0.014s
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
