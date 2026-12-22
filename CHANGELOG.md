# Changelog

Historial de versiones del proyecto, al estilo de *Keep a Changelog*. Las versiones entregadas se conservan en las etiquetas `entrega-*`; el trabajo completo está integrado en `main`.

## Entrega — memoria (v1 → v17)

**Fecha de entrega:** 18 de diciembre de 2026.

- **v1** (`entrega-memoria`, 17/12/2026): memoria A4 final con las cuatro correcciones de estilo y precisión.
- **v2** (18/12/2026): cierra TODO, afina TLB, reduce repeticiones y redondea cifras.
- **v3** (18/12/2026): aclara máquinas, unidades y paralelismo de memoria; poda repeticiones.
- **v4** (18/12/2026): concreta el paralelismo de memoria y unifica unidades TSC.
- **v5** (18/12/2026): pulido de redacción y primera versión v5.
- **v6** (18/12/2026): reduce repeticiones y afina la redacción.
- **v7** (18/12/2026): integra la versión final y ajusta la nota de la Tabla 7, la Sec. 8.3 y el Anexo C.
- **v8** (18/12/2026): simplifica detalles técnicos y añade el resultado del temporizador.
- **v9** (18/12/2026): aclara etiquetas, escala de W y leyendas de las figuras E1/E3.
- **v10** (18/12/2026): aclara el cálculo de los IC de la Tabla 5.
- **v11** (18/12/2026): simplifica el contenido, revisa referencias y el título de la Fig. 4.
- **v12** (18/12/2026): tablas y figuras detrás de su párrafo y elimina la fórmula de conversión.
- **v13** (18/12/2026): enlaces clicables en las referencias del PDF.
- **v14** (18/12/2026): correcciones menores de texto y guionado.
- **v15** (18/12/2026): precisa cuatro cifras de E3 según los datos.
- **v16** (18/12/2026): sustituye símbolos por texto sencillo.
- **v17** (18/12/2026, `entrega-memoria-v17`): explica el predictor de 2 bits y quita la versión corregida no ejecutada. **Versión entregada.**

## Entrega — presentación (v1 → v10)

**Fecha de entrega:** 20 de diciembre de 2026.

- **v1** (`entrega-presentacion`, 14/12/2026): presentación 16:9 base alineada con la memoria.
- **v2** (18/12/2026): nueva versión alineada con la memoria v11.
- **v3** (18/12/2026): alinea las diapositivas 5 y 11 y quita la de preguntas.
- **v4** (18/12/2026): alinea con la memoria v17 y centra las diapositivas con hueco.
- **v5** (18/12/2026): quita el límite del fallo de diseño de E3.
- **v6** (18/12/2026): quita «sobremesa» y «portátil» de la diapositiva 7.
- **v7** (20/12/2026): simplifica la nota de LFENCE en Zen 2.
- **v8** (20/12/2026): refuerza la conclusión 2 y añade «Lo que no esperábamos».
- **v9** (20/12/2026): L1d con los valores de la memoria y conclusión 3 coherente con los límites.
- **v10** (20/12/2026, `entrega-presentacion-v10`): la columna del modelo se llama «Ejecución transitoria», como en la memoria. **Versión entregada.**

## Ampliación parte 1 — sin privilegios (fases 0–11)

**Fecha:** 21 de diciembre de 2026. Rama `ampliacion`.

- **Fase 0:** preparación, guion maestro reanudable, aviso en `AGENTS.md` y comprobación inicial de `make`/`make test`.
- **Fase 1:** E3 v2 en tres sesiones y comparativa v1 vs v2 (LFENCE 202,9 % y máscara 2,5 % a 64 MiB).
- **Fase 2:** frecuencia real del núcleo (4,32 GHz) y recálculo de L1d (4,02 ciclos).
- **Fase 3:** L3 frente a TLB con páginas grandes `madvise` (resultado preliminar de 32 MiB, corregido en la Fase 17).
- **Fase 4:** E2 real con umbral 138: baseline 100 % (8000/8000) y defensas 0 %.
- **Fase 5:** barrido de entrenamientos y modelo de umbral (≥3 entrenamientos; umbral útil 98–178 ciclos).
- **Fase 6:** Clang no disponible; SLH se documenta y se salta (se mide en la Fase 13).
- **Fase 7:** estudio de compilador GCC −O0/−O2/−O3; la máscara sigue presente y su coste baja con la optimización.
- **Fase 8:** mapa fino de caché con saltos en 32→40 KiB, 512→640 KiB y 16→20 MiB.
- **Fase 9:** tres heatmaps 2D de coste (baseline, LFENCE y máscara).
- **Fase 10:** variación térmica de frecuencia (medianas 4,274–4,328 GHz, 1,27 %).
- **Fase 11:** primera versión del informe extendido de la ampliación.

## Ampliación parte 2 — con privilegios (fases 12–20)

**Fechas:** 21 y 22 de diciembre de 2026. Rama `ampliacion`.

- **Fase 12** (21/12): comprobación de Clang 18.1.3, perf 6.8.12 y cpupower 6.8.12.
- **Fase 13** (21/12): defensa SLH de Clang: coste 33,5 % a 4 KiB y 7,6 % a 64 MiB; E2 0/8000.
- **Fase 14** (21/12): contadores de hardware con perf: LFENCE baja el IPC de 1,56 a 1,00 y sube L2 fill/cycle de 0,36 a 0,57.
- **Fase 15** (21/12): medidas a frecuencia fija (2,3 GHz); los sobrecostes relativos y las conclusiones no cambian.
- **Fase 17** (22/12): páginas grandes garantizadas (`vm.nr_hugepages=256`); la meseta de L3 llega a 16 MiB, no a 32; páginas liberadas.
- **Fase 18** (22/12): barrido de stride y tamaño de línea detectado de 64 B; asociatividad no estimada.
- **Fase 19** (22/12): E2 afinado a frecuencia fija; mejor ancho de banda 311,7 bytes/s con `attempts=50`, `train=5`; errores en bits 0–6.
- **Fase 16** (22/12): mitigaciones del kernel en estado ON (E2 baseline 100 %, defensas 0 %; E3 v2 completo); la parte OFF se omitió por decisión del usuario y el portátil quedó con mitigaciones activas.
- **Fase 20** (22/12): informe extendido v2 y cierre de la ampliación (`resumen.md` y `DOSSIER.md`).

## Ampliación parte 3 — con privilegios II (fases 21–30)

**Fecha:** 22 de diciembre de 2026. Rama `ampliacion3`, fusionada después en `main` (`0d5660b`).

- **Fase 21** (22/12): workflow de CI en `.github/workflows/ci.yml` y badge en el README.
- **Fase 22** (22/12): dashboard HTML autocontenido (`report/ampliacion/dashboard.html`) generado desde los CSV y PNG.
- **Fase 23** (22/12): E2 con secreto binario aleatorio; el bit 7, que nunca fallaba con ASCII, puede fallar con secreto binario.
- **Fase 24** (22/12): cuarta defensa SSV de GCC (`__builtin_speculation_safe_value`): coste 104,26 % a 4 KiB y 204,53 % a 64 MiB; eficacia 0/8000.
- **Fase 25** (22/12): canales Flush+Reload (100 %) y Flush+Flush (93,75 %) con baseline; defensas 0/800; Prime+Probe documentado como no viable.
- **Fase 26** (22/12): RAPL no soportado por `perf stat` en esta CPU AMD; documentado y saltado.
- **Fase 27** (22/12): ventana de especulación: 100 % hasta 32 operaciones de retardo y 0 % desde 64.
- **Fase 28** (22/12): SMT ON frente a OFF: LFENCE a 64 MiB pasa de 205,00 % a 210,99 %; conclusión cualitativa sin cambios; SMT restaurado.
- **Fase 29** (22/12): intento de asociatividad de caché; sin escalón concluyente (medianas planas ~46 ciclos), documentado como trabajo abierto.
- **Fase 30** (22/12): paper LaTeX (`report/ampliacion/paper/paper.pdf`), Dockerfile probado y `docs/REPRODUCIR.md`; DOSSIER con Parte IV.

## Fusiones

- **2026-12-22 09:31 — `f276956`** (`Merge branch 'ampliacion' into main: entrega y ampliación completas`): integra la entrega congelada y las partes 1 y 2 de la ampliación (fases 0–20). Las etiquetas `entrega-*` no se movieron.
- **2026-12-22 14:56 — `0d5660b`** (`Merge branch 'ampliacion3' into main: ampliación 3 (fases 21–30)`): integra la parte 3 (fases 21–30). Las etiquetas `entrega-*` no se movieron.

## Finalización del repositorio

**Fecha:** 22 de diciembre de 2026. Integrado en `main` mediante el commit de fusión `0d5660b`; las etiquetas `entrega-*` no se movieron.

- README principal reescrito, dossier de resultados, índice de documentación, hoja de ruta, este changelog y limpieza del árbol.
