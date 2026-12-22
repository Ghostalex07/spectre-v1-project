# Datos

Los datos crudos y los CSV viven aquí. La política es simple: **se conservan, no
se editan a mano y las figuras se pueden regenerar desde ellos**.

## Estructura

```text
data/
  <machine_id>/
    env_<machine_id>.txt
    poc_<machine_id>.txt
    e1_<machine_id>.csv
    e2_<machine_id>_baseline.csv
    e2_<machine_id>_lfence.csv
    e2_<machine_id>_mask.csv
    e2_<machine_id>_baseline_O0.csv   # control opcional
    e3_<machine_id>_baseline.csv
    e3_<machine_id>_lfence.csv
    e3_<machine_id>_mask.csv
    canonical_session.txt                  # sesión principal para E1 (opcional)
  <machine_id>/<session_id>/
    env_<machine_id>.txt
    e1_<machine_id>.csv
    e1_hierarchy_<machine_id>.csv
    e1_hierarchy_hugepage_<machine_id>.csv   # E1 jerárquico con THP
    e1_timer_<machine_id>.csv
    core_freq_<machine_id>_before.csv        # frecuencia de núcleo
    core_freq_<machine_id>_after.csv
    e3_sweep_<machine_id>_<session_id>.csv   # barrido E3 nuevo
  simulation/
    spectre_model.csv
  excluded_sessions.txt
  derived/
```

- `machine_id` debe coincidir con la fila de [`docs/machines.md`](../docs/machines.md).
- Las campañas nuevas pueden usar `data/<machine_id>/<session_id>/` para el
  entorno y E1 (calibración, jerárquico y temporizador). Los análisis aceptan
  ambas estructuras y, sin `--session-id`, eligen la sesión más reciente.
- `env_*.txt`: salida de `lscpu`, kernel, GCC, microcódigo, mitigaciones, THP,
  CFLAGS, git y gobernador.
- `poc_*.txt`: salida de la prueba de viabilidad de Fase 0.
- `e1_*.csv`: latencias de caché.
- `e2_*.csv`: recuperación del secreto por variante. Es **validación opcional**
  de hardware; la explicación del mecanismo va en el modelo y en el análisis
  documental.
- `e3_*.csv`: sobrecoste por variante en el formato antiguo (una configuración,
  firma `scripts/run_e3.sh <machine_id> <variant>`).
- `e3_sweep_<machine_id>_<session_id>.csv`: barrido de sensibilidad nuevo
  (W, predictibilidad, tamaño de array y bloques intercalados). Se genera con
  `scripts/run_e3.sh <machine_id> sweep`. No se mezcla con el E3 antiguo.
- `e3_order_<machine_id>.txt`: orden aleatorizado de las variantes en el modo
  legacy de E3, para que la secuencia de medición quede registrada. El barrido
  nuevo guarda la semilla y el bloque en cada fila.
- `simulation/spectre_model.csv`: salida del modelo conceptual de
  `analysis/simulate_spectre.py`; no es una medida de hardware.
- `excluded_sessions.txt`: sesiones excluidas de los resultados principales,
  con formato `session_id | motivo` y comentarios con `#`. Se aplica a la
  agregación de E1 y a las tablas derivadas.
- `derived/`: tablas agregadas generadas por `analysis/`; no se editan a mano.
  `compare_machines.csv`, `e1_plateaus.csv` y `e3_sweep_*` incluyen la sesión o
  sesiones de origen; en E3, `scope=session` separa A y B y `scope=agregado`
  combina sus bloques.
  `compare_machines.csv` es la tabla comparativa principal que genera
  `analysis/compare_machines.py`. Contiene solo E1: `hit_median_low/high`,
  `miss_median_low/high`, percentiles p5/p95, `tsc_status`, `tsc_mhz`,
  `hit_ns` y `miss_ns`. Si falta `tsc_freq_<machine_id>.csv`, `tsc_status` dice
  `PENDIENTE: medir frecuencia TSC` y los valores dependientes quedan vacíos.
  E2 solo se añade con `--with-e2` y es un anexo; E3 **no** se mezcla aquí.
  La comparación E3 válida es condición a condición en
  `data/derived/e3_cross_machine.csv` y `report/historico/e3_cross_machine.md`.
  `e1_zen2_vs_zen3.csv` es la tabla de mesetas en ns y ciclos de núcleo
  aproximados; `tsc_resolution.csv` guarda el paso efectivo del TSC.

## Datos de referencia incluidos

`data/ryzen5pro5675u/` contiene los datos de referencia del Ryzen, incluidos
los datos antiguos de la raíz y cuatro sesiones de la metodología nueva:

- `20261124-200944`: E1 calibración, E1 jerárquico, temporizador y E3 barrido.
- `20261125-084943`: la misma campaña, en un arranque distinto.
- `20261125-141147` (A): la misma campaña, con la máscara nueva y 15 bloques.
- `20261125-143804` (B): repetición de A en otro arranque.

Las cuatro sesiones permiten comprobar repetibilidad. El umbral tomó 184, 138,
161 y 138 ciclos, así que debe registrarse por sesión y no copiarse de una máquina
o sesión a otra. Los datos antiguos de la raíz se conservan para no romper
análisis previos. El resultado principal de E3 usa **A y B**; las variantes
`mask` de `20261124-200944` y `20261125-084943` están obsoletas porque se
generaron antes de corregir la máscara aritmética. Sus CSV no se modifican.

`data/ryzen5pro5675u_final/` es **legacy**: se generó con la metodología
anterior (E2 hardware y E3 de un solo bucle). Se conserva como referencia
histórica y comprobación cruzada, pero **no se usa en la comparación principal**,
no se citan sus cifras E2 y su E3 no es comparable con el barrido nuevo. Es la
misma microarquitectura que `ryzen5pro5675u`, así que tampoco cuenta como una
CPU distinta para el objetivo de 2–3 microarquitecturas.

`data/ryzen5pro4650g/` es la **segunda microarquitectura** (AMD Zen 2 / Renoir,
Ryzen 5 PRO 4650G). Contiene dos sesiones:

- `20261201-180834` (S1): comprobación.
- `20261201-183440` (S2): sesión principal; `canonical_session.txt` la fija para
  E1 y las figuras, de forma que un clon nuevo no dependa de `mtime`.

S2 registra `git_dirty: si` porque después de S1 se regeneraron derivados,
figuras y tablas; `git-estado.txt` confirma que no hay cambios en `src/`,
`scripts/` ni `analysis/`. El gobernador fue `powersave` y la L3 útil es de
4 MiB por CCX (8 MiB totales en 2 instancias); la meseta de L3 se calcula con
esa capacidad por CCX, no con los 8 MiB totales. Los CSV crudos ocupan ~54 MB,
de los cuales ~42 MB son los tres ficheros de temporizador de 100.000 muestras
por sesión.

La simulación conceptual de referencia está en
`data/simulation/spectre_model.csv` y se regenera con `make simulate`. No es una
medida de hardware: sirve para explicar el mecanismo y comparar las variantes de
forma reproducible.

La campaña de cada compañero debe usar los valores del protocolo y quedar
identificada con su propio `machine_id` y su `session_id`.

## Esquemas CSV

### E1

```text
machine_id,cpu,family,model,stepping,microcode,kernel,gcc,flags,mode,sample,cycles
```

- `mode`: `hit` o `miss`.
- `sample`: índice de muestra.
- `cycles`: latencia medida con `rdtscp`.

### E1 jerárquico

```text
machine_id,session_id,timestamp,working_set_bytes,node_size_bytes,hops,repetition,total_cycles,cycles_per_load,seed,pinned_cpu,hugepage,anon_hugepages_kb
```

- `working_set_bytes`: tamaño del buffer; `node_size_bytes`: nodo (64 B).
- `hops`: cargas medidas; `repetition`: índice de repetición.
- `cycles_per_load = total_cycles / hops`.
- `seed`: semilla de Sattolo; `hugepage`: `none`, `madvise` o
  `madvise-failed`; `pinned_cpu`: CPU observada.
- `anon_hugepages_kb`: delta de `AnonHugePages` de
  `/proc/self/smaps_rollup` al tocar el buffer; `-1` si no se pudo leer.
- El buffer se alinea a 2 MiB. Con `--hugepage` se llama a
  `MADV_HUGEPAGE` antes de tocarlo y la salida del script es
  `e1_hierarchy_hugepage_<machine_id>.csv`.

### E1 asociatividad

Mide la asociatividad de L1d, L2 y L3 con un ciclo de `N` direcciones que
caen en el mismo conjunto de caché (misma dirección módulo `vías_supuestas ×
línea × conjuntos`, con línea de 64 B y vías supuestas 8 para L1d y L2, y 16
para L3). Cada dirección apunta a la siguiente y se mide el coste medio de un
acceso dependiente (`cycles_per_load = total_cycles / hops`). Si `N` cabe en
las vías reales el ciclo da aciertos; al pasar a `vías + 1` la línea se expulsa
en cada vuelta y la latencia salta al nivel siguiente.

```text
machine_id,cpu,family,model,stepping,microcode,kernel,gcc,flags,session_id,timestamp,level,stride_bytes,ways,hops,repetition,total_cycles,cycles_per_load,pinned_cpu,hugepage,anon_hugepages_kb
```

- `level`: `L1`, `L2` o `L3`.
- `stride_bytes`: separación entre direcciones del mismo conjunto: 4096 (L1),
  65536 (L2) o 1048576 (L3), calculada con las vías supuestas (8, 8 y 16).
- `ways`: número de direcciones del ciclo de conflicto (`1..max-ways`).
- `hops`: accesos encadenados medidos por repetición.
- `repetition`: índice de repetición.
- `total_cycles`: ciclos TSC de la medida; `cycles_per_load`: cociente anterior.
- `pinned_cpu`: CPU en la que se ejecutó la medida.
- `hugepage`: `madvise` si se pidió página grande para L2/L3, `madvise-failed`
  si falló, `none` para L1; el buffer se alinea a 2 MiB y se toca tras
  `madvise(MADV_HUGEPAGE)`.
- `anon_hugepages_kb`: delta de `AnonHugePages` en `/proc/self/smaps_rollup`
  durante la medida; 0 si no aplica (L1) y -1 si no se pudo leer.

Criterio de detección (documentado también en `docs/metrics.md`): para cada nivel se calcula la mediana de `cycles_per_load` por `ways` y se busca el primer `k` (`1 <= k < max-ways`) con `mediana(k+1) >= 1.5 * mediana(k)` y `mediana(k+1) - mediana(k) >= 2.0` ciclos TSC. El salto debe sostenerse: si existe `k+2`, se exige también `mediana(k+2) >= 1.5 * mediana(k)` y `mediana(k+2) - mediana(k) >= 2.0` ciclos TSC, para no confundir un pico aislado de una sola vía con un cambio de meseta. Para L2 se ignoran los saltos con `k < 8` y para L3 los de `k < 16`, porque desbordar los niveles inferiores (L1d/L2) que comparten los bits bajos del índice también produce un salto de latencia. Se informa `k` como número de vías: `k` direcciones caben y `k+1` provoca el salto. Si no se cumple, el nivel se declara no detectado.

### Frecuencia del núcleo

```text
machine_id,session_id,timestamp,phase,repetition,adds,tsc_delta,tsc_mhz,time_ns,core_freq_ghz,cpu_pinned
```

- `phase`: `before` o `after` respecto a E1 jerárquico.
- `adds`: sumas dependientes de latencia 1 ciclo ejecutadas en la cadena.
- `tsc_delta`: ciclos TSC medidos con `rdtscp` alrededor de la cadena.
- `tsc_mhz`: frecuencia TSC usada (medida o pasada con `--tsc-mhz`).
- `time_ns = tsc_delta * 1000 / tsc_mhz`.
- `core_freq_ghz = adds / time_ns`; no se supone L1d = 4.

### E1 coste del temporizador

```text
machine_id,session_id,timestamp,repetition,sample,pinned_cpu,cycles
```

- `cycles`: intervalo vacío `lfence;rdtscp;lfence;rdtscp`.
- No se resta de E1; se analiza como distribución.

### Frecuencia TSC

```text
machine_id,cpu,family,model,stepping,microcode,kernel,gcc,flags,repetition,interval_ms,wall_ns,tsc_delta,tsc_mhz,cpu_pinned
```

- `tsc_mhz`: `tsc_delta * 1000 / wall_ns`; es una estimación, no una medida
  privilegiada del MSR.
- Se mide con `scripts/run_tsc_freq.sh` durante `collect_env`/`run_all` de las
  sesiones nuevas. Sin `SESSION_ID` se guarda en `data/<machine_id>/`; con
  `SESSION_ID`, en `data/<machine_id>/<session_id>/`.

### E2 — validación opcional de hardware

```text
machine_id,cpu,family,model,stepping,microcode,kernel,gcc,flags,variant,threshold,train,run,byte,guess,score1,score2,success,cycles
```

- `variant`: `baseline`, `lfence` o `mask`.
- `success`: 1 si `guess` coincide con el byte secreto, 0 si no.
- `cycles`: vacío en E2.
- `byte`: 0–39 para el secreto de 40 bytes.
- `guess`: 0–255.
- `train`: número de aciertos de entrenamiento por ataque.
- `score1`, `score2`: **conteos de aciertos** (0..attempts), no ciclos.
- `threshold`: umbral de E1 de esa máquina.

### E3 — sobrecoste

```text
machine_id,cpu,family,model,stepping,microcode,kernel,gcc,flags,variant,iterations,run,cycles_per_iteration,total_cycles
```

- `variant`: `baseline`, `lfence` o `mask`.
- `iterations`: iteraciones del bucle de coste.
- `run`: repetición (0..reps-1).
- `cycles_per_iteration`: `total_cycles / iterations`.
- `total_cycles`: ciclos totales del bucle.

### E3 — barrido de sensibilidad

```text
machine_id,session_id,timestamp,variant,flags,work_per_iter,predictability_mode,out_of_range_fraction,array_bytes,iterations,repetition,block_id,total_cycles,cycles_per_iter,seed,pinned_cpu,design_version,evict_bytes
```

- `work_per_iter`: W dependiente del dato cargado.
- `predictability_mode`: `inrange` o `random_pX` (X = 1, 10, 50).
- `out_of_range_fraction`: fracción real de índices fuera de rango.
- `array_bytes`: tamaño del array de datos.
- `block_id` / `repetition`: bloque aleatorizado y repetición dentro del bloque.
- `cycles_per_iter = total_cycles / iterations`.
- `seed`: semilla base de generación de índices y del orden de variantes.
- `design_version`: `v2-fresh-evict` en los CSV nuevos. Los CSV históricos no
  traen la columna y se etiquetan como `v1-reused`.
- `evict_bytes`: tamaño del buffer de expulsión recorrido antes de cada medida
  (`67108864` por defecto; `0` si se desactiva).

En `v2-fresh-evict` los índices se generan de nuevo en cada bloque con una
semilla derivada de `seed`, la combinación y el bloque. Las tres variantes y
las repeticiones del bloque comparten el conjunto (emparejamiento), pero dentro
de una medida los índices en rango usan líneas de caché distintas sin
reemplazo. Si `iterations` supera el número de líneas, el binario avisa y
muestrea con reemplazo. El CSV histórico `v1-reused` reutilizaba el mismo
conjunto en todas las medidas; **no se mezcla con v2 en la misma fila** de las
tablas derivadas.

El análisis del barrido es `analysis/plot_e3_sweep.py`; `analysis/plot_e3.py`
sigue leyendo solo el E3 antiguo. Cada script detecta la cabecera y no mezcla
formatos.

La comparativa entre máquinas se escribe en
`data/derived/e3_cross_machine.csv` (`analysis/e3_conditions.py`) y solo
contiene filas agregadas por condición, no por sesión. El sobrecoste es
relativo al baseline de la misma condición; no se comparan ciclos absolutos
entre máquinas.

Los CSV de las sesiones `20261124-200944` y `20261125-084943` se generaron con
un `load_mask` anterior que no conservaba el salto condicional. **No se
modifican**: se conservan como evidencia histórica. El análisis excluye la
variante `mask` de esas sesiones y avisa; `baseline` y `lfence` siguen siendo
válidos. Las campañas nuevas usan el `load_mask` corregido.

## Nombres

```text
e1_ryzen5pro5675u.csv
e2_ryzen5pro5675u_baseline.csv
e2_ryzen5pro5675u_lfence.csv
e2_ryzen5pro5675u_mask.csv
e3_ryzen5pro5675u_baseline.csv
```

El `machine_id` va en minúsculas y sin espacios. Si hay varias configuraciones
del mismo equipo, añade un sufijo claro (`_turbo`, `_noturbo`, etc.) y explícalo
en `docs/machines.md`.

## Reglas

- UTF-8, saltos de línea LF, separador coma y cabecera en la primera fila.
- No editar un CSV crudo a mano. Si hay que corregirlo, conserva el original y
  crea `*_fixed.csv` con una nota en el PR.
- No borrar ejecuciones negativas: un equipo que no filtra es un resultado.
- No mezclar en el mismo archivo `-O0` y `-O2`; usa el sufijo de flags.
- No mezclar VM y equipos nativos en la comparación principal; si se incluye una
  VM, que esté marcada.
- No subir binarios, `.o`, `perf.data` ni trazas pesadas.
- Si un CSV supera los 5 MB, pregunta antes de commitearlo.
- Los datos deben ser reproducibles: mismo código, mismas flags y el comando
  usado documentado en el PR o en `env_*.txt`.
- Los CSV se generan con los scripts; no se teclean a mano.
