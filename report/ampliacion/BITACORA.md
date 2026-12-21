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
