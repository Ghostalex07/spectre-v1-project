# Plan de ampliación del proyecto Spectre V1

> Guía para seguir el proyecto **después de la entrega**, desde un solo portátil.
> Está escrita para que **OpenCode la ejecute de forma autónoma**: tú lanzas la
> campaña una vez, dejas el portátil tranquilo, y OpenCode mide, analiza, escribe
> y guarda todo sin ir preguntándote paso a paso. Tú revisas al final.
>
> Si eres un agente de IA (OpenCode): este documento es tu guion. Respeta
> `AGENTS.md`, y además la sección 2 (autonomía) y la sección 3 (reglas duras de
> la ampliación). Donde este documento y `AGENTS.md` choquen en algo de permisos,
> manda la sección 2, porque el usuario la ha autorizado expresamente.

---

## 1. Qué hay y qué queremos conseguir

La memoria y la presentación ya están entregadas y **congeladas** en estas
etiquetas de Git, que no se tocan nunca:

| Qué | Etiqueta |
|---|---|
| Memoria entregada | `entrega-memoria-v17` |
| Presentación de la defensa | `entrega-presentacion-v10` |

El repositorio tiene **más código del que se llegó a usar** en la entrega. La
ampliación lo aprovecha para responder las preguntas que quedaron abiertas y para
ir más allá. Objetivo general: convertir el trabajo en un **estudio extendido**
de Spectre V1 que, si quisierais, daría para un segundo informe.

### Lo que vamos a conseguir, por bloques

**A. Cerrar lo que quedó abierto en la memoria**
1. Repetir E3 con el diseño corregido (sin el fallo de reutilización de índices).
2. Medir la frecuencia real del núcleo y comprobar el supuesto de «L1d = 4 ciclos».
3. Separar el efecto de la L3 del del TLB con páginas grandes.

**B. Hacer de verdad lo que solo se argumentó**
4. Ejecutar el ataque real E2 muchas veces y medir su **tasa de éxito** y su
   **ancho de banda** (bytes/segundo), con y sin defensa.
5. Medir cómo cambia el ataque según el **entrenamiento** y el **umbral**.

**C. Ampliar el alcance (lo nuevo y ambicioso)**
6. Añadir una **tercera defensa**: la de Clang (`-mspeculative-load-hardening`,
   SLH) y compararla con LFENCE y la máscara, en coste y en eficacia.
7. **Estudio del compilador:** ver si la máscara sobrevive con `-O0`, `-O2`,
   `-O3` y con GCC frente a Clang.
8. **Mapa completo de la caché:** barrer muchos tamaños para detectar
   automáticamente dónde está cada nivel (L1, L2, L3) y el tamaño de línea.
9. **Mapas 2D de coste (heatmaps):** coste de cada defensa en función de W y del
   porcentaje de fallos de predicción, de un vistazo.
10. **Comportamiento térmico:** ver si la frecuencia del portátil baja en una
    campaña larga y cuánto afecta a las medidas.

**D. Empaquetarlo**
11. Un informe extendido en `report/ampliacion/` (Markdown, y opcionalmente LaTeX)
    con todo lo anterior, generado a partir de los datos reales.

No todo saldrá; algunas preguntas puede que se queden sin respuesta clara. Eso se
escribe tal cual: **no se inventan resultados** (regla de `AGENTS.md`).

Este plan supone que el portátil es el **Ryzen 5 PRO 5675U** (`machine_id`
`ryzen5pro5675u`). Si usas otro ordenador, cambia el `machine_id`. Si es de otra
marca o generación (por ejemplo un Intel), mejor: sería una microarquitectura
más que comparar, y el plan lo aprovecha igual.

---

## 2. Autonomía: cómo trabaja OpenCode solo

La idea es que **tú lances la campaña una vez** (cuando vayas a dejar el portátil
sin usar un buen rato, por ejemplo por la noche) y OpenCode haga todo el ciclo.

### 2.1 Permisos que el usuario concede para la rama `ampliacion`

Trabajando **solo en la rama `ampliacion`**, OpenCode tiene permiso para, sin
volver a preguntar:
- compilar, medir y ejecutar los scripts de `scripts/`;
- crear y modificar archivos en `src/`, `scripts/`, `analysis/`, `tests/`,
  `docs/`, `data/<machine_id>/`, `data/derived/ampliacion/`, `figures/ampliacion/`
  y `report/ampliacion/`;
- hacer commits y **push de la rama `ampliacion`** (no de `main`);
- repetir una sesión que salga mal y continuar con la siguiente fase.

### 2.2 Cuándo OpenCode SÍ tiene que parar y avisar

Para la ejecución, deja el repositorio en un estado limpio, escribe lo que pasó en
la bitácora (sección 2.4) y espera al usuario si ocurre cualquiera de estas cosas:
- un `make` o un `make test` falla y no consigue arreglarlo en un intento
  razonable;
- una medida da algo imposible o absurdo (frecuencia negativa, tiempos 100×
  fuera de lo esperado, la caché «no se ve»);
- haría falta `sudo`, cambiar el kernel/mitigaciones, o instalar algo que no
  está;
- algo tocaría `main`, las etiquetas `entrega-*`, `report/latex/`,
  `report/entrega/`, `report/presentacion/`, `references/` o los datos de
  referencia protegidos;
- algo se saldría del alcance (otra variante de Spectre, Meltdown, atacar otro
  proceso o el sistema).

### 2.3 Resumible (por si se corta)

OpenCode crea un script maestro `scripts/run_ampliacion.sh` que ejecuta las fases
en orden y deja una **marca por fase terminada** en
`report/ampliacion/estado.txt`. Si la campaña se interrumpe (se cierra el portátil,
se corta OpenCode), al relanzar **continúa por la fase onde se quedó**, sin repetir
lo ya hecho. Cada fase hace su propio commit al terminar.

### 2.4 Bitácora

OpenCode mantiene `report/ampliacion/BITACORA.md`: una línea por acción
importante, con fecha y hora, comando lanzado, y resultado (ok / repetido /
fallo). Es lo primero que lees tú cuando vuelves.

### 2.5 Qué prepara el usuario antes de lanzar

- Portátil **enchufado** y en modo de energía normal (no ahorro).
- Navegador y programas pesados **cerrados**.
- No usar el portátil mientras mide (déjalo quieto).
- Tener tiempo de sobra: la campaña completa puede ser **1–3 horas** según la CPU.

---

## 3. Reglas duras de la ampliación

Se suman a las de `AGENTS.md`:

1. **Todo en la rama `ampliacion`.** Nunca en `main`.
2. **No se toca lo entregado:** `report/latex/`, `report/entrega/`,
   `report/presentacion/`, ni las etiquetas `entrega-*`.
3. **Datos nuevos en sesiones nuevas:** `data/<machine_id>/<session_id>/`. No se
   sobrescribe ninguna sesión anterior ni `data/ryzen5pro5675u_final/`.
4. **Derivados nuevos aparte:** `data/derived/ampliacion/` y `figures/ampliacion/`.
   No se regeneran los CSV ni las figuras de la entrega.
5. **Resultados en `report/ampliacion/resultados.md`**, una sección por fase, con
   fecha, comandos y lo que salió (también si sale mal).
6. **`make test` tiene que pasar** antes de cada commit. Todo código nuevo lleva
   su test en `tests/`.
7. **Mismo alcance:** solo Spectre V1, en procesos propios y máquinas propias.
8. **Sin `sudo`.** Si una medida necesita permisos (p. ej. `perf`), se intenta sin
   ellos; si no se puede, se apunta y se sigue.
9. **No se inventan resultados.** Una máquina que no filtra se documenta así.

---

## 4. Las fases

Orden pensado de más seguro y útil a más experimental. El script maestro las
ejecuta en este orden.

### Fase 0 · Preparación
- Crea la rama `ampliacion` desde `main`.
- Crea `report/ampliacion/` con `resultados.md`, `BITACORA.md` y `estado.txt`.
- Crea `data/derived/ampliacion/` y `figures/ampliacion/`.
- Crea el script maestro `scripts/run_ampliacion.sh` (con checkpoints y bitácora).
- Añade a `AGENTS.md` un aviso de dos líneas: proyecto entregado; trabajo nuevo en
  `docs/ampliacion.md`, rama `ampliacion`. (El usuario autoriza este cambio.)
- Comprueba que `make` y `make test` pasan y que las etiquetas `entrega-*` no se
  han movido.

### Fase 1 · E3 con el diseño corregido (v2)
**Qué saber:** el coste real de LFENCE y la máscara con 64 MiB, cuando de verdad se
va a memoria y no a la L3.
**Por qué:** la campaña entregada reutilizaba índices; `src/e3_sweep.c` ya trae el
diseño `v2-fresh-evict` que lo corrige (índices nuevos por bloque, sin repetir
líneas, con expulsión de 64 MiB antes de medir).
**Ejecutar:** 3 sesiones, 3–5 min cada una.
```bash
make
PROFILE=session ./scripts/run_e3.sh ryzen5pro5675u   # ×3, idealmente separadas
```
**Analizar:** que el CSV tenga `design_version=v2-fresh-evict`; que el efecto de la
primera medida (antes hasta +162 %) desaparezca; que sin defensa con 64 MiB el
tiempo por iteración esté entre ~20 y ~120 ns (si sale ~10 ns, sigue midiendo L3);
tabla v1 vs v2 en `data/derived/ampliacion/e3_v1_vs_v2.csv` y figura; comprobar que
con 4 KiB no cambia respecto a la entrega.
**Salió bien si:** 3 sesiones v2 + tabla + figura + conclusión «coste real con
64 MiB: LFENCE X %, máscara Y %».

### Fase 2 · Frecuencia real del núcleo
**Qué saber:** a qué GHz va el núcleo al medir, para comprobar el supuesto de
«L1d = 4 ciclos» de la memoria.
**Cómo:** `src/core_freq.c` encadena sumas de 1 ciclo; del tiempo sale la
frecuencia.
**Ejecutar** (antes y después de E1, para ver el efecto del calor):
```bash
./scripts/run_core_freq.sh ryzen5pro5675u before
./scripts/run_e1_hierarchy.sh ryzen5pro5675u
./scripts/run_core_freq.sh ryzen5pro5675u after
```
**Analizar:** frecuencia mediana y variación; recalcular ciclos de L1d; si
before/after difieren mucho, el portátil baja la frecuencia al calentarse.
**Salió bien si:** conclusión «frecuencia real X GHz; L1d = Y ciclos; supuesto de
4 ciclos se confirma / no».

### Fase 3 · L3 frente a TLB con páginas grandes
**Qué saber:** hasta qué tamaño llega de verdad la L3 de 16 MiB.
**Por qué:** a partir de 8 MiB sube el tiempo, pero no se sabe si es la L3 o el
TLB. Con páginas grandes (2 MiB, vía `madvise`, sin `sudo`) el TLB casi no estorba.
**Ejecutar:**
```bash
./scripts/run_e1_hierarchy.sh ryzen5pro5675u
HUGEPAGE=1 ./scripts/run_e1_hierarchy.sh ryzen5pro5675u
```
**Analizar:** comprobar que `anon_hugepages_kb > 0` (si es 0, no se concedieron:
fase no válida, se apunta). Comparar curvas con
`analysis/plot_e1_hierarchy_hugepage.py`. Si con páginas grandes la L3 aguanta
cerca de 16 MiB, el salto de 8 MiB era el TLB.
**Salió bien si:** figura de las dos curvas + conclusión «con páginas grandes la L3
llega hasta X MiB».

### Fase 4 · El ataque real E2: tasa de éxito y ancho de banda
**Qué saber:** cada cuánto el ataque recupera bien el secreto, y a qué velocidad,
con y sin defensa. **Esto es Spectre funcionando de verdad** (contra un secreto del
propio programa, en este portátil; nada de otros procesos).
**Por qué:** en la memoria la eficacia solo se argumentó, con una ejecución.
**Pasos:**
1. **Calibrar el umbral ese día** (cambia entre sesiones; en el 5675U ha salido
   80, 184 y 138). Ejecutar E1, elegir el umbral con `docs/thresholds.md`,
   apuntarlo. Lo llamamos `T`.
2. Ejecutar el ataque muchas veces por variante:
```bash
./scripts/run_e1.sh ryzen5pro5675u          # para calibrar T
THRESHOLD=T RUNS=200 ./scripts/run_e2.sh ryzen5pro5675u baseline
THRESHOLD=T RUNS=200 ./scripts/run_e2.sh ryzen5pro5675u lfence
THRESHOLD=T RUNS=200 ./scripts/run_e2.sh ryzen5pro5675u mask
```
**Analizar:** por variante, porcentaje de bytes correctos con intervalo de
confianza de Wilson al 95 %; ancho de banda aproximado (bytes correctos por
segundo) de la versión sin defensa; esperado ~100 % sin defensa y ~0 % con las
defensas. Dejar claro que **0 % no demuestra invulnerabilidad**, solo que este
ataque así no funciona.
**Salió bien si:** tabla de tasas e intervalos + ancho de banda + conclusión.

### Fase 5 · El ataque según entrenamiento y umbral
**Qué saber:** cuánto entrenamiento necesita el ataque y cómo de sensible es al
umbral.
**Ejecutar** (barridos del propio E2, sin tocar el sistema):
```bash
for t in 1 2 3 5 8 16 32; do
  TRAIN=$t THRESHOLD=T RUNS=100 ./scripts/run_e2.sh ryzen5pro5675u baseline
done
# y un barrido de umbral alrededor de T (p. ej. T-40 … T+40) reusando los datos de E1
```
**Analizar:** curva «tasa de éxito frente a entrenamientos» (¿a partir de cuántos
el ataque ya va fino?) y curva «tasa frente a umbral» (cómo de fino hay que afinar
T). Figuras en `figures/ampliacion/`.
**Salió bien si:** dos curvas + conclusión «el ataque necesita ≥N entrenamientos y
el umbral útil está entre A y B».

### Fase 6 · Una tercera defensa: SLH de Clang (si hay Clang)
**Qué saber:** cómo se compara la defensa automática de Clang
(`-mspeculative-load-hardening`, SLH) con LFENCE y la máscara, en coste y eficacia.
**Por qué:** la memoria la cita como comparación pendiente (`docs/limitations.md`).
**Cómo:** si `clang` está instalado, compilar una variante del bucle de E3 y del
ataque E2 con SLH (`CC=clang`, añadiendo el flag), medir su coste con el mismo
barrido de la Fase 1 y su eficacia con la Fase 4.
**Si no hay Clang:** se apunta «Clang no disponible» y se salta. (No se instala
nada sin permiso.)
**Analizar:** añadir SLH a las tablas de coste y de eficacia, al lado de LFENCE y
la máscara.
**Salió bien si:** SLH aparece en las comparativas, o queda anotado por qué no.

### Fase 7 · Estudio del compilador
**Qué saber:** si la máscara sobrevive a distintas optimizaciones y compiladores.
**Por qué:** en la memoria el compilador llegó a **eliminar** la máscara escrita de
forma normal; conviene mapear cuándo pasa.
**Cómo:** compilar el bucle con `-O0`, `-O2`, `-O3` (y con Clang si está), y con
`make asm` comprobar en el ensamblador si la máscara sigue presente en cada caso.
También medir si el coste de la máscara cambia con la optimización.
**Salió bien si:** tabla «optimización × compilador → ¿máscara presente? / coste».

### Fase 8 · Mapa completo de la caché
**Qué saber:** detectar automáticamente dónde está cada nivel de caché y el tamaño
de línea, en vez de darlo por sabido.
**Cómo:** barrer muchos tamaños finos con E1 jerárquico y buscar los «saltos» con
un script de análisis nuevo; opcionalmente, un barrido de *stride* para estimar el
tamaño de línea (64 bytes esperado).
**Salió bien si:** tabla «nivel → tamaño detectado / latencia» y figura anotada con
los saltos.

### Fase 9 · Mapas 2D de coste (heatmaps)
**Qué saber:** ver de un vistazo el coste de cada defensa según W y el porcentaje de
fallos de predicción.
**Cómo:** con los datos de E3 (de la Fase 1, más un barrido 2D si hace falta),
dibujar un heatmap por variante (W en un eje, % de fallos en el otro, color =
sobrecoste).
**Salió bien si:** tres heatmaps (baseline, LFENCE, máscara; y SLH si lo hay) en
`figures/ampliacion/`.

### Fase 10 · Comportamiento térmico
**Qué saber:** si en una campaña larga el portátil baja la frecuencia (throttling)
y cuánto mueve eso las medidas.
**Cómo:** `core_freq` repetido a lo largo de toda la campaña (OpenCode lo intercala
automáticamente) y una gráfica de frecuencia frente al tiempo.
**Salió bien si:** gráfica frecuencia-tiempo + nota de cuánto varió y qué implica
para las comparaciones en ns.

### Fase 11 · Informe extendido
**Qué saber:** juntarlo todo.
**Cómo:** `report/ampliacion/resumen.md` (y, si quieres, un LaTeX nuevo en
`report/ampliacion/` que **no** toca la memoria entregada) con: preguntas de la
memoria respondidas, tablas y figuras nuevas, qué cambia y qué se mantiene, qué
queda abierto. Todo a partir de datos reales del repositorio.
**Salió bien si:** informe de 4–8 páginas que se sostiene solo.

---

## 5. El prompt maestro (lánzalo una vez)

Deja `ampliacion.md` en la raíz del proyecto y pega esto en OpenCode cuando el
portátil esté listo (enchufado, cerrado todo, y con tiempo por delante):

```text
Lee AGENTS.md y ampliacion.md ENTEROS antes de nada. Vas a ejecutar la ampliación
de forma autónoma siguiendo ampliacion.md.

Primero mueve ampliacion.md a docs/ampliacion.md dentro de una rama nueva llamada
ampliacion creada desde main.

Tienes mi autorización para trabajar sin preguntarme paso a paso dentro de la rama
ampliacion, según la sección 2 de ese documento: compilar, medir, crear y editar
archivos en las carpetas permitidas, hacer commits y push de la rama ampliacion, y
repetir sesiones que salgan mal. El portátil es ryzen5pro5675u, está enchufado y
sin nada abierto; no lo voy a usar mientras mides.

Ejecuta las fases 0 a 11 en orden, usando el script maestro scripts/run_ampliacion.sh
que debes crear en la fase 0 (con checkpoints en report/ampliacion/estado.txt y
bitácora en report/ampliacion/BITACORA.md, para poder reanudar si se corta). Haz un
commit al terminar cada fase. Escribe los resultados en
report/ampliacion/resultados.md, también los que salgan mal o no concluyan; no
inventes nada.

PÁRATE y déjame una nota en BITACORA.md solo si pasa algo de la sección 2.2:
make/make test falla y no lo arreglas, una medida da algo imposible, haría falta
sudo o instalar algo, o algo tocaría main, las etiquetas entrega-*, lo entregado,
references/ o el alcance del proyecto. Clang o perf que no estén: se apunta y se
salta, no es motivo de parada.

No toques main, ni las etiquetas entrega-memoria-v17 y entrega-presentacion-v10, ni
report/latex, report/entrega o report/presentacion.

Cuando termines (o cuando te pares), escríbeme en BITACORA.md y en un mensaje un
resumen en palabras sencillas: qué fases se hicieron, qué salió, qué quedó
pendiente y qué deberías revisar yo.
```

Si prefieres ir fase a fase en vez de todo de golpe, pídeselo así: «haz solo la
Fase N de docs/ampliacion.md de forma autónoma y párate al terminar».

---

## 6. Tu parte: revisar sin depender de nadie

Cuando OpenCode termine (o por la mañana):

1. Abre `report/ampliacion/BITACORA.md`: te cuenta qué pasó, en orden.
2. Abre `report/ampliacion/resultados.md`: una sección por fase con los números.
3. Comprueba tú lo básico:
   - `git branch` → estás en `ampliacion`;
   - `make test` → pasa;
   - `git log --oneline` → hay un commit por fase;
   - las etiquetas `entrega-*` siguen igual (`git tag` las lista).
4. Para cada fase, mira si lo que dice «Salió bien si…» se cumple. Si algo no
   cuadra, pídele a OpenCode que lo revise antes de darlo por bueno.

**Cuándo pedir una revisión externa** (a Claude, de vez en cuando, no para cada
paso):
- al terminar la Fase 1 (el análisis v1 vs v2 es el más delicado);
- si algún resultado contradice la memoria;
- antes de enseñar el informe extendido.

Para eso basta decir: «revisa la rama `ampliacion` y comprueba
`report/ampliacion/resultados.md` contra los datos».

**Si algo se rompe:** lo entregado está a salvo en `main` y en sus etiquetas; nada
de la rama `ampliacion` lo toca. Una sesión mala no se borra: se anota en
`data/excluded_sessions.txt` con el motivo y se repite.

### Lista de control

- [ ] Fase 0 · Preparación y script maestro
- [ ] Fase 1 · E3 con diseño v2
- [ ] Fase 2 · Frecuencia real del núcleo
- [ ] Fase 3 · L3 frente a TLB (páginas grandes)
- [ ] Fase 4 · Ataque E2: tasa de éxito y ancho de banda
- [ ] Fase 5 · Ataque según entrenamiento y umbral
- [ ] Fase 6 · Tercera defensa (SLH de Clang)
- [ ] Fase 7 · Estudio del compilador
- [ ] Fase 8 · Mapa completo de la caché
- [ ] Fase 9 · Mapas 2D de coste (heatmaps)
- [ ] Fase 10 · Comportamiento térmico
- [ ] Fase 11 · Informe extendido
