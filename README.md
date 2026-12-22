<h1 align="center">Spectre V1: el precio de defender la especulación</h1>

<p align="center">
  <em>Ejecución especulativa, predicción de saltos y canales laterales en caché — medido y explicado en dos generaciones de AMD.</em>
</p>

<p align="center">
  <img src="https://github.com/Ghostalex07/spectre-v1-project/actions/workflows/ci.yml/badge.svg" alt="CI">
  <img src="https://img.shields.io/badge/lenguajes-C%20%7C%20Python-blue" alt="Lenguajes">
  <img src="https://img.shields.io/badge/tests-121%20passing-success" alt="Tests">
  <img src="https://img.shields.io/badge/reproducible-Docker-informational" alt="Docker">
  <img src="https://img.shields.io/badge/asignatura-Arquitecturas%20Avanzadas%20·%20UNIE-lightgrey" alt="Asignatura">
</p>

---

## ¿Qué es esto?

Un procesador moderno **adelanta trabajo** (especula) para ir más rápido. **Spectre V1**
aprovecha esa especulación para leer datos que no debería, dejando una huella en la
caché que se puede medir. Defenderse cuesta rendimiento: ese coste es el tema de este
proyecto.

Medimos cómo filtra la especulación y **cuánto cuesta cada defensa** en dos CPU de AMD
de generaciones distintas — **Zen 2** (Ryzen 5 PRO 4650G) y **Zen 3** (Ryzen 5 PRO
5675U) — y después ampliamos el estudio con contadores de hardware, cuatro defensas,
dos canales laterales y la medida de la ventana de especulación. Todo el ataque se
ejecuta **contra el secreto del propio programa**, en nuestras máquinas.

> **En una frase:** la especulación deja una huella medible en la caché; frenarla con
> `LFENCE` cuesta **mucho** más (hasta +836 %) que volverla inofensiva con una máscara
> de índice (+2,5 % de mediana).

<p align="center">
  <img src="figures/e1_hierarchy_ns_comparada.png" width="70%" alt="Jerarquía de caché Zen 2 vs Zen 3"><br>
  <sub><b>Latencia por nivel de caché.</b> Zen 2 y Zen 3 son casi idénticas salvo en la L3: 9,6 ns frente a 11,3 ns (+17 %).</sub>
</p>

---

## Contenido

- [Resultados principales](#resultados-principales)
- [Un vistazo visual](#un-vistazo-visual)
- [Documentos destacados](#documentos-destacados)
- [Mapa del repositorio](#mapa-del-repositorio)
- [Cómo reproducir](#cómo-reproducir)
- [Entrega y ampliación](#entrega-y-ampliación)
- [Cómo seguir](#cómo-seguir)
- [Autores](#autores)

---

## Resultados principales

| Pregunta | Resultado | Fuente |
|---|---|---|
| ¿Difiere la L3 entre Zen 2 y Zen 3? | 9,6 ns vs 11,3 ns — **+17 %** más lenta en Zen 3 | `data/derived/e1_l3_plateau_common.csv` |
| ¿Cuánto cuesta `LFENCE` a 64 MiB? | Mediana **+203 %** (hasta +836 %) | `data/derived/ampliacion/e3_v1_vs_v2.csv` |
| ¿Cuánto cuesta la **máscara** a 64 MiB? | Mediana **+2,5 %** | `data/derived/ampliacion/e3_v1_vs_v2.csv` |
| ¿Y la defensa de Clang (**SLH**)? | Intermedia: **+7,6 %** a 64 MiB | `data/derived/ampliacion/e3_slh_summary_f13.csv` |
| ¿Y el `__builtin` de GCC (**SSV**)? | **+204 %** — resulta ser `LFENCE` por dentro | `data/derived/ampliacion/e3_ssv_summary_f24.csv` |
| ¿Funciona el ataque? | Baseline **100 %** (8000/8000); todas las defensas **0 %** | `data/derived/ampliacion/e2_rates_f4.csv` |
| ¿Depende de una sola técnica? | No: Flush+Reload 100 %, Flush+Flush 94 %; defensas 0 % en ambas | `data/derived/ampliacion/e2_channels_f25.csv` |
| ¿Por qué cuesta tanto `LFENCE`? | Hunde el IPC de 1,56 a **1,00** (serializa, mata el paralelismo de memoria) | `data/derived/ampliacion/perf_counters_f14.csv` |
| ¿Cuánto dura la ventana de especulación? | Entre **32 y 64** operaciones | `data/derived/ampliacion/spec_window_f27.csv` |
| ¿Frecuencia real y coste de L1d? | **4,32 GHz**, L1d = **4,0 ciclos** (confirma el supuesto) | `data/derived/ampliacion/f2_core_freq_summary.csv` |
| ¿Tamaño de línea de caché? | **64 bytes** | `data/derived/ampliacion/stride_f18.csv` |
| ¿Asociatividad de la caché? | **8 vías** en L1d y **8 vías** en L2 (salto 8→9); L3 no detectable con este método | `data/ryzen5pro5675u/20261222-145149-e1assoc/e1_assoc_ryzen5pro5675u.csv` |

<sub>Todas las cifras salen de los CSV del repositorio. Donde la ampliación corrige a la memoria entregada (p. ej. la L3 con páginas grandes llega a 16 MiB, no 32), se indica en el <a href="report/ampliacion/DOSSIER.md">dossier</a>.</sub>

---

## Un vistazo visual

<table>
  <tr>
    <td align="center" width="50%">
      <img src="figures/ampliacion/e3_v1_vs_v2_f1.png" width="100%"><br>
      <sub><b>Coste de las defensas (E3 v2).</b> LFENCE se dispara; la máscara apenas se mueve.</sub>
    </td>
    <td align="center" width="50%">
      <img src="figures/ampliacion/spec_window_f27.png" width="100%"><br>
      <sub><b>Ventana de especulación.</b> El ataque funciona hasta ~32 operaciones y muere a las 64.</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="figures/ampliacion/e2_channels_f25.png" width="100%"><br>
      <sub><b>Canales laterales.</b> El ataque no depende de Flush+Reload; Flush+Flush también funciona.</sub>
    </td>
    <td align="center" width="50%">
      <img src="figures/ampliacion/heatmap_lfence_f9.png" width="100%"><br>
      <sub><b>Mapa de coste de LFENCE</b> según trabajo por iteración y fallos de predicción.</sub>
    </td>
  </tr>
</table>

> 🔎 **Para explorarlo todo sin abrir el código:** abre
> [`report/ampliacion/dashboard.html`](report/ampliacion/dashboard.html) en el navegador.

---

## Documentos destacados

| Documento | Qué es |
|---|---|
| 📄 [Memoria entregada (PDF)](report/entrega/memoria.pdf) | El trabajo defendido (etiqueta `entrega-memoria-v17`) |
| 🖥️ [Presentación (PDF)](report/entrega/presentacion.pdf) | Las 13 diapositivas de la defensa (`entrega-presentacion-v10`) |
| 📚 [**Dossier de resultados**](report/ampliacion/DOSSIER.md) | Todo, de la entrega a la ampliación, en un documento navegable |
| 📘 [**Memoria extendida (PDF)**](report/memoria-extendida/memoria-extendida.pdf) | Informe técnico extendido: metodología, cuatro defensas, perf, canales y apéndices |
| 📝 [Paper extendido (PDF)](report/ampliacion/paper/paper.pdf) | El estudio ampliado en formato artículo |
| 📊 [Dashboard interactivo](report/ampliacion/dashboard.html) | Figuras y tablas en una sola página |
| 🗺️ [Hoja de ruta](docs/ROADMAP.md) | Lo que queda por hacer |

---

## Mapa del repositorio

| Carpeta | Contenido |
|---|---|
| [`src/`](src/) | Código C: E1 (caché y jerarquía), E2 (ataque), E3 (defensas y barrido), temporizadores |
| [`scripts/`](scripts/) | Scripts de campaña (`run_e1.sh`, `run_e2.sh`, `run_e3.sh`…) y entorno |
| [`analysis/`](analysis/) | Análisis y figuras en Python, modelo conceptual y generación del dashboard |
| [`data/`](data/) | Medidas crudas por máquina y sesión, y datos derivados (`data/derived/`) |
| [`figures/`](figures/) | Figuras de la entrega y de la ampliación (`figures/ampliacion/`) |
| [`report/`](report/) | Memoria, presentación, dossier, paper y ampliación |
| [`docs/`](docs/) | Manual, guías, planes de ampliación, índice y hoja de ruta |
| [`tests/`](tests/) | Pruebas automáticas (`make test`) |

---

## Cómo reproducir

```bash
make              # compila todos los binarios
make test         # pruebas automáticas (121 tests)
make entrega      # regenera la memoria entregada y el ZIP
make validate     # valida los CSV de medidas

# Una campaña de medida (en una máquina real):
./scripts/run_e1_hierarchy.sh ryzen5pro5675u
./scripts/run_e3.sh ryzen5pro5675u
```

**Sin instalar nada**, con la cápsula reproducible:

```bash
docker build -t spectre-v1 .      # ver docs/REPRODUCIR.md
docker run --rm spectre-v1 make test
```

El manual completo está en [`docs/manual.md`](docs/manual.md), la campaña por máquina en
[`docs/campaign.md`](docs/campaign.md) y el guion de la ampliación en
[`docs/ampliacion.md`](docs/ampliacion.md), [`docs/ampliacion2.md`](docs/ampliacion2.md)
y [`docs/ampliacion3.md`](docs/ampliacion3.md).

---

## Entrega y ampliación

- **Entrega congelada.** La memoria y la presentación defendidas están fijadas en las
  etiquetas `entrega-memoria-v17` y `entrega-presentacion-v10`, y **no se modifican**.
  Reproducen exactamente lo entregado.
- **Ampliación.** Todo el estudio ampliado (fases 0–30: E3 corregido, el porqué del
  coste con `perf`, cuatro defensas, dos canales laterales, ventana de especulación,
  CI, dashboard, paper y Docker) está ya integrado en `main`. La entrega sigue intacta
  bajo sus etiquetas.
- **Alcance.** Solo Spectre V1, contra el secreto del propio programa, en máquinas del
  grupo.

---

## Cómo seguir

El trabajo abierto está en [`docs/ROADMAP.md`](docs/ROADMAP.md): comparación de
mitigaciones del kernel ON/OFF, asociatividad de la caché y una tercera máquina (Intel).
El registro técnico de la ampliación está en
[`report/ampliacion/resultados.md`](report/ampliacion/resultados.md) y
[`report/ampliacion/BITACORA.md`](report/ampliacion/BITACORA.md).

---

## Autores

**Alejandro Blanco · Alejandro Gonzalo · Daniel del Molino**
Arquitecturas de Computadores Avanzadas — UNIE, curso 2026–2027.
