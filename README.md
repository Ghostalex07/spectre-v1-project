# Spectre V1 — Proyecto de Arquitecturas de Computadores Avanzadas

Repositorio de trabajo para el proyecto **Spectre V1: ejecución especulativa,
predicción de saltos y canales laterales en caché**.

**Entregable final:** [`report/entrega/memoria.pdf`](report/entrega/memoria.pdf) (fuente LaTeX en `report/latex/`, paquete en `report/entrega/memoria-latex.zip`). La versión entregada corresponde a la etiqueta `entrega-memoria`.

Presentación de la defensa: [`report/entrega/presentacion.pdf`](report/entrega/presentacion.pdf).

El objetivo es explicar cómo la ejecución especulativa puede filtrar información
a través de la caché y medir el **coste en rendimiento** de **LFENCE** y del
**enmascarado de índices** en distintos procesadores.

El enfoque experimental, revisado tras el feedback del profesor, es:

- **E1:** caracterización de la caché (experimento principal): calibración
  hit/miss y barrido jerárquico de pointer chasing.
- **E2:** análisis documental + modelo conceptual
  (`analysis/simulate_spectre.py`). No es un experimento práctico.
- **E3:** impacto de las mitigaciones en rendimiento (experimento principal).

## Cómo empezar

```bash
git clone git@github.com:Ghostalex07/spectre-v1-project.git
cd spectre-v1-project

make
make smoke
make test

./scripts/collect_env.sh <machine_id>
./scripts/run_e1.sh <machine_id> 10000 64
python3 analysis/plot_e1.py --machine-id <machine_id>

./scripts/run_e1_hierarchy.sh <machine_id>
./scripts/run_e1_timer.sh <machine_id>
python3 analysis/plot_e1_hierarchy.py --machine-id <machine_id>
```

Elige el umbral en el valle del histograma, anótalo en
[`docs/thresholds.md`](docs/thresholds.md) y ejecuta la campaña:

```bash
THRESHOLD=<T> ./scripts/run_all.sh <machine_id> <T>
```

El manual completo, con todos los comandos y la interpretación de cada
resultado, está en [`docs/manual.md`](docs/manual.md). El modelo conceptual de
E2 se explica en [`docs/simulation.md`](docs/simulation.md):

```bash
python3 analysis/simulate_spectre.py --attempts 200 --train 5 \
  --out data/simulation/spectre_model.csv \
  --figure figures/simulation_spectre.png
```

## Documentación

| Documento | Contenido |
|---|---|
| [`PLAN.md`](PLAN.md) | Plan, fases, experimentos, protocolo, cronograma y riesgos |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Acceso, flujo de trabajo, roles y definición de “hecho” |
| [`docs/onboarding.md`](docs/onboarding.md) | Primeros pasos y Fase 0 |
| [`docs/campaign.md`](docs/campaign.md) | Campaña final por máquina: qué hace cada integrante |
| [`docs/campaign-checklist.md`](docs/campaign-checklist.md) | Checklist para cerrar la campaña y abrir el PR |
| [`docs/ai-prompt.md`](docs/ai-prompt.md) | Prompt para que la IA de cada compañero ejecute su campaña |
| [`docs/manual.md`](docs/manual.md) | Manual completo del harness |
| [`docs/simulation.md`](docs/simulation.md) | Modelo conceptual de E2 y sus límites |
| [`docs/e2-anexo.md`](docs/e2-anexo.md) | PoC de E2 como anexo ilustrativo (no es resultado) |
| [`docs/plan-cambios.md`](docs/plan-cambios.md) | Plan y decisiones de la reorientación |
| [`docs/asm/`](docs/asm/) | Desensamblado de las variantes de E3 |
| [`docs/metrics.md`](docs/metrics.md) | Métricas, IC y esquemas CSV |
| [`docs/thresholds.md`](docs/thresholds.md) | Umbral de cada máquina |
| [`docs/machines.md`](docs/machines.md) | Ficha de cada equipo |
| [`docs/troubleshooting.md`](docs/troubleshooting.md) | Errores típicos |
| [`docs/glossary.md`](docs/glossary.md) | Glosario |
| [`report/report.md`](report/report.md) | Informe de trabajo intermedio (25/11/2026), anterior a la memoria final; histórico |
| [`docs/report-guide.md`](docs/report-guide.md) | Guía del informe |
| [`docs/defense-guide.md`](docs/defense-guide.md) | Guía de la defensa y demo |
| [`docs/limitations.md`](docs/limitations.md) | Alcance, límites y qué no se puede afirmar |
| [`references/`](references/README.md) | Paper, PoC y material de consulta |

## Estructura

```text
spectre-v1-project/
  Makefile
  README.md
  PLAN.md
  CONTRIBUTING.md
  AGENTS.md
  src/
    common.h
    spectre.h
    e1_cache.c
    e1_hierarchy.c
    e1_timer.c
    tsc_freq.c
    e2_spectre.c
    e3_mitigations.c
    e3_sweep.c
  scripts/
    common.sh
    collect_env.sh
    run_e1.sh
    run_e1_hierarchy.sh
    run_e1_timer.sh
    run_tsc_freq.sh
    run_e2.sh
    run_e3.sh
    run_all.sh
    smoke.sh
    demo.sh
  analysis/
    common.py
    compare_machines.py
    e3_conditions.py
    compare_extended.py
    session_quality.py
    regenerate.py
    validate_data.py
    plot_e1.py
    plot_e1_hierarchy.py
    plot_e2.py
    plot_e3.py
    plot_e3_sweep.py
    simulate_spectre.py
    summarize_results.py
    requirements.txt
  tests/
    test_compare_machines.py
    test_e1_hierarchy.py
    test_e3_asm.py
    test_e3_sweep.py
    test_simulate_spectre.py
    test_stats.py
    test_stats_extra.py
    test_summarize_results.py
    test_validate_data.py
  data/<machine_id>/
  data/derived/
  data/simulation/
  figures/
  docs/
  report/
  slides/
  references/
```

## Estado

- [x] Propuesta definida.
- [x] Repositorio y documentación de colaboración.
- [x] Harness E1/E3 compilable y con `make smoke`.
- [x] E1/E3 validados en el Ryzen 5 PRO 5675U de referencia.
- [x] Modelo conceptual de E2 (`analysis/simulate_spectre.py`).
- [x] Enfoque reorientado: E1/E3 empíricos; E2 documental y simulación.
- [x] Resumen de resultados con IC bootstrap (`make summary`).
- [x] E1 jerárquico y coste del temporizador implementados; campaña de referencia hecha en el Ryzen.
- [x] E3 con barrido de sensibilidad y verificación del ensamblador.
- [x] Esqueleto del informe con resultados actuales.
- [x] Campaña multi-máquina con dos microarquitecturas: Zen 3 (5675U) y Zen 2 (4650G).
- [ ] Tercera microarquitectura (opcional, por ejemplo Intel).
- [x] Anexo E2 confirmado como ilustrativo, subordinado al modelo y a la literatura.
- [x] Informe (memoria en `report/entrega/`).
- [ ] Defensa final.

La campaña de referencia del Ryzen está en `data/ryzen5pro5675u/`, con cuatro
sesiones en arranques distintos (`20261124-200944`, `20261125-084943`,
`20261125-141147` y `20261125-143804`). Sirve para comprobar repetibilidad, no
para comparar microarquitecturas. `data/ryzen5pro5675u_final/` es **legacy**
(metodología antigua) y no se usa en la comparación principal. La segunda
microarquitectura es el Ryzen 5 PRO 4650G (Zen 2), en
`data/ryzen5pro4650g/`, con S2 (`20261201-183440`) como sesión canónica. Consulta
[`data/README.md`](data/README.md).

## Resultados de referencia

### E1 y E3 (experimentación principal)

E1 calibración en el Ryzen 5 PRO 5675U:

| Sesión | hit mediana | miss mediana | Umbral |
|---|---:|---:|---:|
| `20261124-200944` | 69 | 322 | 184 |
| `20261125-084943` | 46 | 276 | 138 |
| `20261125-141147` (A) | 46 | 299 | 161 |
| `20261125-143804` (B) | 46 | 276 | 138 |

El umbral debe elegirse por sesión, no copiarse. E1 jerárquico (ciclos/carga):

| Nivel | `20261124` | `084943` | A | B |
|---|---:|---:|---:|---:|
| L1d | 3,55 | 2,16 | 2,14 | 2,13 |
| L2 | 10,21 | 6,47 | 6,43 | 6,72 |
| L3 | 298,29 | 29,35 | 29,87 | 30,26 |
| Memoria | 361,49 | 284,67 | 269,27 | 274,75 |

La primera sesión se midió a ~2,47 GHz y las otras tres a ~4,2–4,3 GHz. Por eso
no se agregan: la L3 de la primera es anómala y las otras tres coinciden en
~29–30 ciclos. No se presenta un valor único de L3.

E3 con el barrido de sensibilidad de A y B (64 condiciones con dos variantes, 128 comparaciones; 15 bloques por sesión):
`LFENCE` va de +5,6 % a +488,7 %, con mediana +138,2 % (2,4× más lento) y ningún
IC que cruce cero. La máscara queda entre −2,2 % y +22,6 %, con mediana +3,5 % y
19 de 64 IC que cruzan cero: coste pequeño, no una ganancia. Las medianas
agregadas de E3 son resúmenes dentro de cada máquina; la comparación entre
máquinas se hace condición a condición en
[`report/e3_cross_machine.md`](report/e3_cross_machine.md). Los E3 de un solo
bucle y las sesiones con la máscara antigua se conservan como comprobación
histórica, no como resultado principal.

### Ryzen 5 PRO 4650G (Zen 2): segunda microarquitectura

Sesión canónica `20261201-183440` (S2), 10.000 muestras por modo y buffer de
64 MiB. E1: hit **74** ciclos (p5 37, p95 74), miss **481** (p5 370, p95 518),
umbral **222**. E1 jerárquico: L1d **3,49**, L2 **10,27**, L3 por CCX **35,60** y
memoria **463,0** ciclos/carga; la L3 útil es la de 4 MiB por CCX, no los 8 MiB
totales.

E3 con el barrido de sensibilidad: `LFENCE` tiene mediana **+156,0 %**
(2,56× más lento) en S2 y un máximo de **+647,9 %** en W=1; `mask` queda en
**+1,5 %** (1,015×). La comparación válida entre máquinas es **condición a
condición**, no un agregado de todas las combinaciones; está en
[`report/e3_cross_machine.md`](report/e3_cross_machine.md). La sesión S2 registra
`git_dirty: si` solo por derivados y figuras generados después de S1; no hay
cambios de código. El gobernador fue `powersave`; la validez se decide por la
meseta de L1d, no por las lecturas de frecuencia en reposo.

Los ciclos TSC **no se comparan directamente entre máquinas**. Las dos
frecuencias TSC ya están medidas: **2295,68 MHz** en el 5675U y **3693,04 MHz**
en el 4650G. La comparativa de E1 usa `hit_ns`/`miss_ns` y marca
`PENDIENTE: medir frecuencia TSC` solo para una máquina futura sin
`tsc_freq_<machine_id>.csv`; E3 se compara condición a condición en
`data/derived/e3_cross_machine.csv`, no por un agregado de todo el barrido.

### E2: modelo conceptual

El modelo conceptual recupera el secreto en `baseline` y no en `lfence`/`mask`.
Son resultados **del modelo**, no medidas de hardware:

```text
baseline  40/40 bytes correctos (modelo)
lfence    0/40 bytes correctos (modelo)
mask      0/40 bytes correctos (modelo)
```

La PoC en hardware del periodo de validación no forma parte de la
experimentación. Se conserva como anexo ilustrativo, subordinado al análisis
documental y al modelo conceptual: [`docs/e2-anexo.md`](docs/e2-anexo.md).

Los detalles y las figuras se regeneran con `make figures`.

## Referencias

El material de consulta está en [`references/`](references/README.md): paper
original, PoC, análisis de Kocher, propuesta P0928R1 y paper de USENIX Security
2025.

## Reglas

- Es un trabajo académico, no producción.
- No cambies la visibilidad del repositorio, los remotos ni los colaboradores.
- No modifiques `references/`.
- No uses `sudo` ni desactives mitigaciones.
- No amplíes el alcance a Meltdown, otras variantes, kernel o cross-process.
- No inventes resultados: un equipo que no filtra es un resultado.
- Las instrucciones para agentes de IA están en [`AGENTS.md`](AGENTS.md).

## Campaña multi-máquina y regeneración

La campaña nueva separa los datos por sesión: `data/<machine_id>/<session_id>/`.
Cada sesión incluye su ficha `env_<machine_id>.txt`, E1 de calibración, E1
jerárquico, coste del temporizador y E3 de barrido. Los datos antiguos de
`data/<machine_id>/` se siguen leyendo.

```bash
SESSION_ID=2026-11-24_01 ./scripts/collect_env.sh <machine_id>
SESSION_ID=2026-11-24_01 ./scripts/run_e1.sh <machine_id>
SESSION_ID=2026-11-24_01 ./scripts/run_e1_hierarchy.sh <machine_id>
SESSION_ID=2026-11-24_01 ./scripts/run_e1_timer.sh <machine_id>
SESSION_ID=2026-11-24_01 PROFILE=default ./scripts/run_e3.sh <machine_id>
```

Para regenerar figuras y tablas a partir de los CSV:

```bash
make figures
make validate
```

`make figures` ejecuta los análisis de E1, E1 jerárquico, E3 antiguo, barrido
E3, la comparativa E3 condición a condición, la comparativa entre máquinas y el
resumen. `make validate` comprueba que cada CSV de una sesión nueva tiene su
ficha de entorno.

Documentos nuevos: [`docs/plan-cambios.md`](docs/plan-cambios.md),
[`docs/e2-anexo.md`](docs/e2-anexo.md) y `docs/asm/`.
