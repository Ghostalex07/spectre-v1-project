# Plan — Revisión final del proyecto y memoria extendida

> Dos cosas en un solo plan:
> **A.** Revisar y **poner al día** todo el repositorio (textos desfasados tras las
> fusiones, CHANGELOG, ROADMAP, enlaces).
> **B.** Crear una **memoria extendida** nueva, formal y bonita, que recoja la
> entrega **más** toda la ampliación (fases 0–30). Se llama distinto y vive en su
> propia carpeta, para que la **memoria entregada no se toque**.
>
> OpenCode: sigue `AGENTS.md`. Trabaja en una rama `memoria-extendida` desde `main`.
> **No** modifiques `report/latex/`, `report/entrega/`, `report/presentacion/` ni
> las etiquetas `entrega-*`. Puedes instalar paquetes de LaTeX con `sudo` si hace
> falta para compilar (ver B.3), pidiéndome la contraseña. `make test` pasa antes de
> cada commit; un commit por bloque.

---

## A. Revisión y puesta al día del proyecto

Tras fusionar las tres ampliaciones en `main`, hay textos que quedaron
desactualizados. Arréglalos **sin inventar nada** (toma las cifras de los CSV):

1. **CHANGELOG.md**
   - Añade las secciones que faltan: **Ampliación parte 2** (fases 12–20) y
     **parte 3** (fases 21–30), una línea por fase, con fecha.
   - Añade **Fusiones:** parte 1→main, parte 2→main, parte 3→main, con sus commits
     de fusión y la fecha.
   - Corrige la línea de "Finalización … sin fusionar en main": ahora **sí** está
     en `main`.

2. **docs/ROADMAP.md**
   - Cambia "tras cerrar la ampliación (fases 0–20)" por **0–30**.
   - El punto 5 (informe extendido en LaTeX) pasa a **hecho**: enlaza la nueva
     memoria extendida (bloque B) y el `paper.pdf`. Deja como abiertos solo los que
     siguen sin hacer (mitigaciones OFF, asociatividad, tercera máquina, E2 entre
     procesos).

3. **Textos desfasados "sin fusionar / rama ampliacion".**
   - En documentos **vigentes** (no en los planes históricos `ampliacion*.md` ni
     `finalizacion.md`, que se quedan como registro), revisa que no afirmen que la
     ampliación está sin fusionar. En concreto `report/ampliacion/BITACORA.md`: si
     tiene una nota final de estado, añade una línea diciendo que todo quedó
     integrado en `main`. No reescribas el historial de la bitácora.

4. **Coherencia de los documentos de resultados.**
   - Repasa que `report/ampliacion/DOSSIER.md` y `resumen.md` incluyan ya la
     **parte 3** (secreto binario, SSV, canales laterales, ventana de especulación,
     SMT, asociatividad intentada). Si falta algo, añádelo tomando las cifras de
     `data/derived/ampliacion/*_f2*.csv`.
   - Regenera el **dashboard** (`python3 analysis/build_dashboard.py` o el script
     que exista) para que incluya las figuras de la parte 3.

5. **Enlaces.** Tras crear la memoria extendida (bloque B), añádela a los enlaces de
   `README.md` (sección "Documentos destacados") y del `DOSSIER.md`.

6. **Verificación de la revisión:** `make test` pasa; `make entrega` sigue dando el
   texto idéntico a `entrega-memoria-v17`; etiquetas intactas; 0 enlaces rotos en
   `README.md` y `DOSSIER.md`.

---

## B. La memoria extendida

### B.1 Qué es y cómo se llama

Un **informe técnico extendido**: la versión definitiva y pulida del estudio, que
parte de la memoria entregada y le suma todo lo medido después. Es un documento
nuevo, **no** una edición de la entregada.

- Carpeta: **`report/memoria-extendida/`**
- Fuente: `memoria-extendida.tex` (+ `referencias.bib` propio, copiado del de la
  entrega y ampliado si hace falta).
- Salida: **`report/memoria-extendida/memoria-extendida.pdf`**
- Título: **"Spectre V1: coste y explicación de las mitigaciones de la ejecución
  especulativa — Informe técnico extendido"** (distinto del de la memoria
  entregada, para que se vean como documentos diferentes).
- Objetivo de forma: **formal, ordenado y bonito**, con portada, índice, secciones
  numeradas, tablas y figuras con pie, referencias y apéndices.

### B.2 Qué incluir (contenido)

Toma el contenido bueno de la memoria entregada (`report/latex/memoria.tex`) y de
`report/ampliacion/DOSSIER.md` / `resumen.md`, mejóralo y amplíalo. Cada cifra, de
su CSV; cada figura, de `figures/` o `figures/ampliacion/`.

**Estructura propuesta** (ajústala si mejora la lectura):

1. **Portada** — título, autores, asignatura, fecha, y una línea de que extiende la
   memoria entregada (`entrega-memoria-v17`), que permanece como entrega oficial.
2. **Resumen / Abstract** — 8–12 líneas: qué se mide, resultado principal
   (LFENCE ≫ máscara), y qué añade la ampliación (el porqué con `perf`, cuatro
   defensas, canales laterales, ventana de especulación).
3. **Índice.**
4. **Introducción** — especulación, Spectre V1, pregunta de investigación, y una
   nota honesta de qué aporta este documento frente a la memoria entregada.
5. **Fundamentos** — ejecución especulativa, estado arquitectónico vs
   microarquitectónico, Spectre V1 (bounds check bypass), Flush+Reload.
6. **Metodología** — las dos máquinas (Zen 2 y Zen 3), el temporizador (TSC,
   rdtscp), pointer chasing con Sattolo, diseño de E1/E2/E3, estadística (mediana,
   IC95, bootstrap), y las garantías (proceso propio, máquinas del grupo).
7. **E1 — Caracterización de la caché.** Latencias por nivel; **L3 +17 %** en
   Zen 3; frecuencia real **4,32 GHz** y **L1d = 4 ciclos** (confirma el supuesto);
   **línea de 64 B**; L3 vs TLB con páginas grandes (**hasta 16 MiB** con páginas
   garantizadas — corrige el 32 MiB del método con `madvise`). Intento de
   asociatividad (no concluyente, documentado).
8. **E2 — El ataque.** Modelo conceptual; ataque real **100 % / 0 %**; entrenamiento
   (≥3 rondas); umbral; **secreto binario** (el "bit 7 nunca falla" era un artefacto
   del texto ASCII); **canales laterales** (Flush+Reload 100 %, Flush+Flush 94 %;
   defensas 0 % en ambos); **ventana de especulación** (~32–64 operaciones); ancho
   de banda.
9. **E3 — Coste de las defensas.** Diseño v2 corregido; las **cuatro defensas**
   (LFENCE, máscara, SLH de Clang, SSV de GCC) en coste y eficacia; heatmaps;
   frecuencia fija (las conclusiones no cambian); efecto de SMT.
10. **El porqué del coste (perf).** Contadores de hardware: LFENCE hunde el IPC a
    1,00 (serializa, mata el paralelismo de memoria); la máscara mantiene el IPC con
    más instrucciones; SLH y SSV. Es la explicación que la memoria entregada dejó
    abierta.
11. **Discusión.** El compromiso rendimiento/seguridad; qué **corrige** este informe
    respecto a la memoria entregada (L3 a 16 MiB, bit 7 artefacto, SSV = LFENCE por
    dentro); qué se confirma.
12. **Limitaciones.** Honestas: mitigaciones del kernel ON/OFF no comparado (solo
    ON); asociatividad no estimada; RAPL no soportado en la CPU; Prime+Probe no
    medido; dos máquinas AMD.
13. **Conclusiones.**
14. **Trabajo futuro** — del ROADMAP.
15. **Referencias** — las de la entrega (verificadas) más las nuevas que se usen.
16. **Apéndices** — A: reproducibilidad (comandos y Docker). B: tablas completas
    (coste por condición, contadores). C: glosario (reutiliza `docs/glossary.md`).

**Mejoras de calidad que quiero** (haz todas las que apliquen):
- Numeración y referencias cruzadas a figuras/tablas/secciones.
- Pies de figura y de tabla claros y autoexplicativos.
- Una tabla **comparativa de las cuatro defensas** (coste 4 KiB / 64 MiB, eficacia,
  tipo) que de un vistazo resuma E3.
- Cifras con sus unidades y, donde aplique, su IC95.
- Nada de jerga sin explicar; mantener el nivel de la memoria entregada (estudiante)
  pero con acabado formal.

### B.3 Forma (LaTeX)

- Clase **`article`** (a4, 11pt) con `\tableofcontents`, o `scrartcl` si queda mejor;
  **no** uses `llncs` (esa es la de la entrega). El objetivo es un informe largo,
  aireado y navegable, no un paper de congreso apretado.
- **Enlaces clicables:** usa `hyperref` (índice, citas y URLs navegables). Si al
  compilar falta `hyperref`/`etoolbox`, instálalos con mi `sudo`
  (`sudo apt install texlive-latex-extra`) — te doy la contraseña — o, si no puedo
  dártela, usa el apaño de `url` + `\UrlBreaks` como en la entrega y sigue.
- Reutiliza las figuras existentes (no regeneres medidas). `\graphicspath` a
  `../../figures/` y `../../figures/ampliacion/`.
- Añade un objetivo al **Makefile**: `make memoria-extendida` que compile el PDF
  (pdflatex + bibtex + pdflatex ×2), **sin** tocar los objetivos `memoria`/`entrega`
  de la entrega.
- Compila limpio: 0 referencias sin definir, 0 overfull/underfull graves. Revisa un
  par de páginas rasterizadas para que no haya figuras cortadas.

### B.4 Qué NO hacer

- No tocar `report/latex/`, `report/entrega/`, `report/presentacion/` ni las
  etiquetas `entrega-*`.
- No inventar datos; si algo no está medido, va en Limitaciones.
- No rehacer medidas: este bloque es solo de redacción y maquetación.

---

## C. Prompt maestro (lánzalo una vez)

Deja `memoria-extendida.md` en la raíz del proyecto y pega esto en OpenCode:

```text
Lee AGENTS.md y memoria-extendida.md ENTEROS. Crea la rama memoria-extendida desde
main y mueve memoria-extendida.md a docs/memoria-extendida.md.

Haz el bloque A (revisión y puesta al día) y el bloque B (memoria extendida) de ese
documento, con un commit por bloque (o por paso si prefieres). No toques la memoria
entregada (report/latex, report/entrega, report/presentacion) ni las etiquetas
entrega-*. No inventes cifras: cada número sale de su CSV.

Puedes instalar paquetes de LaTeX con mi sudo si hace falta para compilar con
hyperref (texlive-latex-extra); pídeme la contraseña en el momento, no la guardes.
Si no estoy para darla, usa el apaño de url/\UrlBreaks de la entrega y sigue.

La memoria extendida va en report/memoria-extendida/memoria-extendida.tex y compila
a memoria-extendida.pdf con un objetivo nuevo del Makefile (make memoria-extendida),
sin tocar los objetivos de la entrega. Estructura y contenido: los de la sección B
del documento. Debe quedar formal, ordenada y bonita: portada, índice, secciones
numeradas, tabla comparativa de las cuatro defensas, figuras con pie, referencias y
apéndices.

Verificación final: make test pasa; make entrega sigue dando el texto idéntico a
entrega-memoria-v17; las etiquetas entrega-* no se han movido;
memoria-extendida.pdf compila sin referencias sin definir ni overfull graves;
README.md y DOSSIER.md enlazan la memoria extendida y no tienen enlaces rotos. Si
algo falla, para y avísame.

Al terminar, push de la rama memoria-extendida y un resumen en palabras sencillas:
qué actualizaste, cuántas páginas tiene la memoria extendida, el resultado de la
verificación, y si quieres que fusione en main como paso aparte.
```

Para ir por partes: «haz solo el bloque A» o «haz solo el bloque B» de
docs/memoria-extendida.md.

---

## D. Tu parte: revisar

1. Abre `report/memoria-extendida/memoria-extendida.pdf`: ¿se lee formal, ordenada y
   completa? ¿Índice, figuras y tabla comparativa bien?
2. `CHANGELOG.md` y `docs/ROADMAP.md` al día.
3. `make test` pasa; etiquetas `entrega-*` intactas; `make entrega` reproduce la
   entrega.
4. README y DOSSIER enlazan la memoria extendida; sin enlaces rotos.
5. Decide si fusionas `memoria-extendida` en `main` (como antes, con commit de
   fusión y sin mover etiquetas).

Si quieres, cuando esté, pídeme un repaso de redacción: «revisa la rama
memoria-extendida y pule la memoria extendida».

### Lista de control

- [ ] A · CHANGELOG, ROADMAP y textos al día; dashboard regenerado
- [ ] B · memoria-extendida.tex escrita, formal y completa
- [ ] B · `make memoria-extendida` compila limpio
- [ ] Enlaces en README y DOSSIER
- [ ] Verificación: make test, entrega intacta, etiquetas, 0 enlaces rotos
