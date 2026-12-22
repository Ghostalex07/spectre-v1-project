# Spectre V1: ejecución especulativa, predicción de saltos y canales laterales en caché

![CI](https://github.com/Ghostalex07/spectre-v1-project/actions/workflows/ci.yml/badge.svg)

Proyecto de la asignatura **Arquitecturas de Computadores Avanzadas (UNIE)** que mide el coste en rendimiento de las mitigaciones de Spectre V1 en procesadores AMD Zen 2 y Zen 3, y amplía el estudio con perf, Clang SLH, frecuencia fija, páginas grandes y tamaño de línea de caché.

## Estado

- **Entrega congelada:** memoria **v17** (`entrega-memoria-v17`, 18/12/2026) y presentación **v10** (`entrega-presentacion-v10`, 20/12/2026). Están en `main` y en las etiquetas `entrega-*`; no se modifican.
- **Ampliación:** partes 1 y 2 terminadas en la rama **`ampliacion`** (último commit de la ampliación, fases 0–20). Esta rama es la **versión completa** del repositorio; aún no se ha fusionado con `main`.
- **Sistema de medida:** AMD Ryzen 5 PRO 5675U (Zen 3) y Ryzen 5 PRO 4650G (Zen 2), siempre contra el secreto del propio programa.

Documentos de entrada:

- Dossier de resultados: [`report/ampliacion/DOSSIER.md`](report/ampliacion/DOSSIER.md)
- Informe extendido: [`report/ampliacion/resumen.md`](report/ampliacion/resumen.md)
- Memoria: [`report/entrega/memoria.pdf`](report/entrega/memoria.pdf) y presentación: [`report/entrega/presentacion.pdf`](report/entrega/presentacion.pdf)
- Hoja de ruta: [`docs/ROADMAP.md`](docs/ROADMAP.md)

## Resultados principales

| Pregunta | Resultado | Fuente |
|---|---|---|
| ¿Difiere la meseta de L3 entre Zen 2 y Zen 3? | 9,64 ns en 4650G frente a 11,28 ns en 5675U (+17,0 %) en la ventana de 1–3 MiB | `data/derived/e1_l3_plateau_common.csv` |
| ¿Cuánto cuesta LFENCE a 64 MiB? | Mediana de **202,9 %** de sobrecoste en E3 v2 (rango 10,4–836,6 %) | `data/derived/ampliacion/e3_v1_vs_v2.csv` |
| ¿Cuánto cuesta la máscara a 64 MiB? | Mediana de **2,5 %** en E3 v2 (rango −10,6–10,2 %) | `data/derived/ampliacion/e3_v1_vs_v2.csv` |
| ¿Dónde queda SLH (Clang)? | Mediana de **7,6 %** a 64 MiB (33,5 % a 4 KiB) | `data/derived/ampliacion/e3_slh_summary_f13.csv` |
| ¿Funciona el ataque E2? | Baseline **100 %** (8000/8000); LFENCE, máscara y SLH **0 %** (0/8000) | `data/derived/ampliacion/e2_rates_f4.csv`, `e2_rates_slh_f13.csv` |
| ¿Cuál es la frecuencia real y el coste de L1d? | **4,32 GHz** y **4,02 ciclos de núcleo** (confirma el supuesto de 4 ciclos) | `data/derived/ampliacion/f2_core_freq_summary.csv` |
| ¿Cuál es el tamaño de línea? | **64 bytes** (saltos de fallos L1 de 24,4 % a 48,7 % entre 32 y 64 B) | `data/derived/ampliacion/stride_f18.csv` |

## Mapa del repositorio

| Carpeta | Contenido |
|---|---|
| [`src/`](src/) | C del harness: E1 (caché y jerarquía), E2 (ataque), E3 (variantes y barrido), temporizadores y `e1_stride` |
| [`scripts/`](scripts/) | Scripts de campaña (`run_e1.sh`, `run_e2.sh`, `run_e3.sh`, `run_ampliacion.sh`, etc.) y entorno |
| [`analysis/`](analysis/) | Análisis y figuras en Python: E1, E2, E3, simulación y `ampliacion.py` (fases 1–20) |
| [`data/`](data/) | Medidas crudas por máquina y sesión, datos derivados y simulación |
| [`figures/`](figures/) | Figuras de la entrega y `figures/ampliacion/` de la ampliación |
| [`report/`](report/) | Memoria, presentación, entrega empaquetada, ampliación y borradores históricos |
| [`docs/`](docs/) | Manual, guías, planes, índice y hoja de ruta |
| [`tests/`](tests/) | Pruebas automáticas (`make test`) |

## Cómo reproducir

```bash
make                              # compila todos los binarios
make test                         # pruebas automáticas
make entrega                      # regenera report/entrega/memoria.pdf y el ZIP
make validate                     # valida los CSV de medidas
./scripts/run_e1.sh ryzen5pro5675u 10000 64
./scripts/run_e1_hierarchy.sh ryzen5pro5675u
```

La campaña completa por máquina está en [`docs/campaign.md`](docs/campaign.md), el manual en [`docs/manual.md`](docs/manual.md) y la ampliación en [`docs/ampliacion.md`](docs/ampliacion.md) y [`docs/ampliacion2.md`](docs/ampliacion2.md). Los resultados de la ampliación se regeneran con `python3 analysis/ampliacion.py phaseN` para cada fase.

## Entrega frente a ampliación

- **Entrega congelada (`main`, etiquetas `entrega-*`):** `report/latex/`, `report/entrega/`, `report/presentacion/`, figuras y datos de entrega. Las etiquetas `entrega-memoria-v17` y `entrega-presentacion-v10` identifican exactamente lo entregado.
- **Ampliación (rama `ampliacion`):** `report/ampliacion/`, `data/derived/ampliacion/`, `figures/ampliacion/` y las mediciones nuevas en `data/ryzen5pro5675u/`. No modifica los archivos entregados.
- El trabajo nuevo se hace en `ampliacion`; si se fusiona en `main`, será con un commit de fusión y sin mover las etiquetas `entrega-*`.

## Cómo seguir ampliando

Consulta [`docs/ROADMAP.md`](docs/ROADMAP.md) para el trabajo abierto y [`docs/ampliacion.md`](docs/ampliacion.md) / [`docs/ampliacion2.md`](docs/ampliacion2.md) para el guion ya ejecutado. El registro técnico está en [`report/ampliacion/resultados.md`](report/ampliacion/resultados.md) y [`report/ampliacion/BITACORA.md`](report/ampliacion/BITACORA.md).

## Autores y asignatura

Alejandro Blanco, Alejandro Gonzalo y Daniel del Molino — **Arquitecturas de Computadores Avanzadas**, UNIE.
