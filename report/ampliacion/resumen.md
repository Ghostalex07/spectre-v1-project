# Ampliación del estudio de Spectre V1 — Informe extendido (partes 1 y 2)

> Informe autónomo generado desde `data/derived/ampliacion/` y las secciones por
> fase de `report/ampliacion/resultados.md`. No modifica la memoria entregada ni
> sus figuras. Todo se midió en el portátil AMD Ryzen 5 PRO 5675U (Zen 3),
> 192 KiB L1d, 3 MiB L2 y 16 MiB L3, contra el secreto del propio programa.
> Las fases 0–11 son la parte 1 (sin privilegios); las fases 12–19 son la parte 2
> (con `perf`, Clang, frecuencia fija, hugepages garantizadas y `sudo` puntual).
> La fase 16 solo tiene estado ON: OFF se omitió a petición del usuario.

## 1. Resumen en una página

- **Coste real de las mitigaciones (E3 v2).** Con 64 MiB y todas las
  predictibilidades, LFENCE cuesta una mediana de **202,9 %** (rango 10,4–836,6 %)
  y la máscara **2,5 %** (−10,6–10,2 %). A 4 KiB no hay cambio sistemático
  frente a v1. Con la misma campaña, SLH queda entre ambas: **33,5 %** a 4 KiB
  y **7,6 %** a 64 MiB.
- **Por qué cuesta cada defensa (perf).** A 64 MiB y W=0, LFENCE sube los
  ciclos/iteración de 751 a 1172 y hunde el IPC de 1,56 a 1,00 sin añadir
  apenas instrucciones; la máscara mantiene el IPC (1,59) y añade trabajo
  trivial (1174 instrucciones/iteración frente a 1174 de baseline). SLH baja el
  IPC a 1,19 y añade accesos (970 instrucciones/iteración, más fallos de caché).
- **Frecuencia.** El núcleo iba a 4,31–4,33 GHz en la medición libre y L1d son
  **4,0 ciclos de núcleo** (4,02), así que el supuesto de 4 ciclos se confirma.
  Con frecuencia fijada a 2,3 GHz los tiempos absolutos casi se duplican, pero
  los sobrecostes relativos y las conclusiones sobre L3 no cambian.
- **L3 frente a TLB.** Con páginas grandes *garantizadas* (`vm.nr_hugepages=256`)
  la meseta de L3 por debajo de 80 ns llega hasta **16 MiB**, no a 32 MiB como
  sugirió la primera aproximación con `madvise`.
- **Ataque E2.** Con umbral 138, baseline recupera **8000/8000 bytes (100 %,
  IC95 99,952–100)** a 21,0 bytes/s; LFENCE, máscara y SLH recuperan 0/8000
  (IC95 0–0,048 %). Hacen falta al menos **3 entrenamientos** para superar el
  90 %; el umbral útil modelado está entre 98 y 178 ciclos. A frecuencia fija,
  el mejor punto confirmado con 100 % de acierto es **attempts=50, train=5**:
  **311,7 bytes/s**.
- **Compilador.** GCC conserva la máscara en −O0, −O2 y −O3; su sobrecoste
  mediano pasa de 6,73 % a 1,10 % y a ≈0 %, según optimización.
- **Caché.** El mapa fino detecta saltos en 32→40 KiB (L1d), 512→640 KiB (L2)
  y 16→20 MiB (L3). El barrido de stride da un **tamaño de línea de 64 bytes**;
  la asociatividad no se estimó.
- **Mitigaciones del kernel.** Solo se midió el estado ON (mitigaciones activas):
  baseline 100 %, LFENCE y máscara 0 %, y el coste de E3 es semejante al de la
  campaña normal. No hay comparación con OFF porque el usuario pidió no hacerla.

## 2. Qué se hizo y cómo se garantiza

La tabla siguiente resume las preguntas y dónde se responde en este informe.

| pregunta | respuesta corta | sección |
|---|---|---|
| ¿Cuánto cuestan LFENCE, máscara y SLH? | LFENCE 202,9 %, máscara 2,5 %, SLH 7,6 % a 64 MiB | 3 |
| ¿Por qué cuesta LFENCE? | serializa y pierde paralelismo: IPC 1,00 frente a 1,56 | 7 |
| ¿Cambia algo con frecuencia fija? | no cambian los sobrecostes relativos ni L3 | 4 |
| ¿Hasta dónde llega la L3 con hugepages? | 16 MiB por debajo de 80 ns | 5 |
| ¿Cuánto acierta E2 y por qué? | 100 % baseline; 0 % defensas; ≥3 entrenamientos | 6 |
| ¿Dónde está el mejor ancho de banda de E2? | 311,7 bytes/s con attempts=50, train=5 | 6 |
| ¿Qué defensa de Clang? | SLH intermedia, eficacia 0/8000 | 8 |
| ¿Qué dice el compilador? | la máscara sobrevive en gcc −O0/−O2/−O3 | 8 |
| ¿Tamaño de línea y asociatividad? | 64 B; asociatividad no medida | 9 |
| ¿Efecto de las mitigaciones del kernel? | solo estado ON; sin comparación OFF | 10 |
| ¿Qué queda abierto? | OFF, asociatividad, extrapolar a otras CPUs | 11 |

Todas las sesiones nuevas se guardan en `data/ryzen5pro5675u/<sesión>/`; los
derivados nuevos en `data/derived/ampliacion/` y las figuras nuevas en
`figures/ampliacion/`. Ningún CSV ni figura de la entrega se regeneró. Cada fase
tiene su sección en `resultados.md`, su commit en la rama `ampliacion` y su
entrada en `BITACORA.md`. El guion maestro de la parte 1 es
`scripts/run_ampliacion.sh`; las mediciones de la parte 2 se documentan con sus
comandos y sesiones en `resultados.md`.

## 3. Coste de las mitigaciones (E3 v2 y SLH)

Diseño v2 (`v2-fresh-evict`): índices nuevos por bloque y expulsión fresca de
64 MiB antes de la región cronometrada. Se hicieron tres sesiones completas de
15 bloques × 2 repeticiones × 8 valores de W × 4 predictibilidades × 2 tamaños
de array. Frente a v1, a 4 KiB la mediana de la diferencia absoluta es 2,6 %
(baseline), 0,2 % (LFENCE) y 6,9 % (máscara), con un máximo de 27,5 % en una
condición; no hay un cambio sistemático. A 64 MiB desaparece el artefacto de
primera medida y LFENCE cuesta de mediana **202,9 %** (rango 10,4–836,6 %);
la máscara **2,5 %** (−10,6–10,2 %); con `inrange` LFENCE sube a 298,3 %
(16,7–836,6 %). Las cifras de la entrega para el patrón LFENCE≫máscara se
mantienen.

La campaña de SLH usa el mismo barrido (clang 18.1.3 con
`-mspeculative-load-hardening` y una variante `slh` del harness). El resumen por
variante es:

| variante | 4 KiB mediana % | 64 MiB mediana % | 64 MiB mín..máx % | 64 MiB inrange % |
|---|---|---|---|---|
| lfence | 125.51 | 209.34 | 8.13 a 831.94 | 289.76 |
| mask | 7.00 | 2.15 | -11.15 a 12.54 | 1.95 |
| slh | 33.52 | 7.57 | -72.95 a 115.64 | 2.16 |

SLH es más cara que la máscara a 4 KiB (33,5 % frente a 7,0 %) y a 64 MiB
(7,6 % frente a 2,2 %), pero mucho más barata que LFENCE (209,3 %). En `inrange`
y 64 MiB se acerca a la máscara (2,16 % frente a 1,95 %). Queda, por tanto,
**entre la máscara y LFENCE**, más cerca de la máscara en el caso 64 MiB y bastante
más lejos a 4 KiB. Su eficacia se midió con el método de la Fase 4 y es
0/8000 (IC95 0–0,048 %), igual que LFENCE y la máscara; baseline 8000/8000.

Figuras: `../../figures/ampliacion/e3_v1_vs_v2_f1.png`,
`../../figures/ampliacion/e3_cost_64mib_v2_f1.png` y los heatmaps de la sección 9.

## 4. Frecuencia real, frecuencia fija y variación térmica

La frecuencia libre del núcleo se midió con una cadena de sumas dependientes:
4,309 GHz antes y 4,325 GHz después de la sesión (TSC 2295,654 MHz). La latencia
L1d a 4 KiB es 2,136 ciclos TSC = 4,08 ciclos TSC de núcleo (4,0 ciclos de
núcleo con la frecuencia real), lo que confirma el supuesto de 4 ciclos. Lo que
se ve en E1 libre no es un TSC averiado, sino que el TSC va a ~2,3 GHz mientras
el núcleo llega a ~4,3 GHz.

En la Fase 15 se fijó el gobernador `performance` con mínimo y máximo 2,3 GHz:
la frecuencia medida quedó en 2,254 GHz (mín. 2,222; máx. 2,257), plana; antes
2,225 y después 2,257 GHz. Con ello, los tiempos absolutos casi se duplican
respecto a la frecuencia libre, pero los sobrecostes relativos de E3 se mantienen
en magnitud y orden:

| array KiB | variante | sobrecoste libre % | sobrecoste fija % | diferencia pp |
|---|---|---|---|---|
| 4 | lfence | 126.13 | 118.05 | -8.08 |
| 4 | mask | 5.99 | 0.20 | -5.79 |
| 65536 | lfence | 202.94 | 196.31 | -6.63 |
| 65536 | mask | 2.47 | 5.64 | 3.18 |

La conclusión es que ni el coste relativo de LFENCE/máscara ni la conclusión
sobre L3 (+17 % en la ventana común) cambian al eliminar la variación de
frecuencia; las diferencias de 3–8 puntos porcentuales entre libre y fija son
del orden de la dispersión entre sesiones. La frecuencia no explica el
LFENCE≫máscara. Durante toda la campaña se tomaron 56 instantáneas de
frecuencia: la mediana por instantánea varió entre 4,274 y 4,328 GHz (1,27 %),
de modo que la variación térmica es pequeña pero obliga a registrar
frecuencia antes/después en cada sesión.

## 5. L3 frente a TLB con páginas grandes

La Fase 3 usó `madvise(MADV_HUGEPAGE)`: `anon_hugepages_kb` llegó a 262144 y
la meseta de L3 parecía llegar a 32 MiB por debajo de 80 ns. Esa medición no
garantizaba que las páginas grandes estuvieran realmente reservadas de antemano.

La Fase 17 reservó **256 páginas de 2 MiB (512 MiB)** con
`vm.nr_hugepages=256`; las 256 estaban libres y `anon_hugepages_kb` volvió a ser
262144. El resultado garantizado es que la meseta por debajo de 80 ns llega
hasta **16 MiB**; a 24 MiB ya se mide 86,9 ns y a 32 MiB 100,5 ns. Los escalones
pequeños no cambian: 4–32 KiB ~2,13 ciclos (0,93 ns), 48–256 KiB ~6,4 ciclos
(2,8 ns), 512 KiB 13,1 ciclos (5,7 ns), 1 MiB 23,2 ciclos (10,1 ns). Por tanto,
la primera aproximación con `madvise` sobreestimaba el alcance de la L3; con
páginas grandes garantizadas el límite observado es 16 MiB. Al terminar se
liberaron las páginas (`vm.nr_hugepages=0`).

Figura: `../../figures/ampliacion/e1_hierarchy_hugepage_f17.png`.

## 6. Ataque E2: tasa, entrenamientos, umbral y mejor ancho de banda

Con el umbral 138 (valle E1: p95 de acierto 46, p5 de fallo 230) y 200
repeticiones, baseline recupera 8000/8000 bytes (100 %, IC95 99,952–100) a
21,0 bytes/s; LFENCE, máscara y SLH recuperan 0/8000 (IC95 0–0,048 %). Un 0 %
observado no demuestra invulnerabilidad: es la tasa estimada con 200
repeticiones y un umbral; no se observa filtración en esas condiciones.

El barrido de entrenamientos (4000 bytes por punto, umbral 138) da:

| entrenamientos | aciertos/total | % correcto | IC95 |
|---|---|---|---|
| 1 | 0/4000 | 0.000 | [0.000; 0.096] |
| 2 | 1403/4000 | 35.075 | [33.611; 36.568] |
| 3 | 4000/4000 | 100.000 | [99.904; 100.000] |
| 5 | 4000/4000 | 100.000 | [99.904; 100.000] |
| 8 | 4000/4000 | 100.000 | [99.904; 100.000] |
| 16 | 4000/4000 | 100.000 | [99.904; 100.000] |
| 32 | 4000/4000 | 100.000 | [99.904; 100.000] |

El primer punto con ≥90 % es **3 entrenamientos**; con 1 no se recupera nada y
con 2 se recupera un 35,1 %. El modelo binomial con las CDF empíricas de E1
sitúa el rango de umbral con tasa esperada ≥90 % entre **98 y 178 ciclos**; en
T=138 predice 100 %.

En la Fase 19, con frecuencia fija y `perf` activo, se afinó attempts y train.
Los barridos rápidos (20 repeticiones, 800 bytes) muestran que con attempts=1
la tasa baja al 89,1 %, mientras que con 2–10 parece 100 %; al confirmar con
200 repeticiones (8000 bytes) los puntos bajos dejan errores y solo algunos
mantienen el 100 %:

| tipo | attempts | train | runs | s | aciertos/total | % correcto | bytes/s | bytes erróneos |
|---|---|---|---|---|---|---|---|---|
| confirm | 2 | 5 | 200 | 1.087 | 7985/8000 | 99.812 | 7345.9062 | 15 |
| confirm | 3 | 5 | 200 | 1.594 | 7963/8000 | 99.537 | 4995.6085 | 37 |
| confirm | 4 | 5 | 200 | 2.121 | 7976/8000 | 99.700 | 3760.4903 | 24 |
| confirm | 10 | 5 | 200 | 5.178 | 7998/8000 | 99.975 | 1544.6118 | 2 |
| confirm | 50 | 5 | 200 | 25.666 | 8000/8000 | 100.000 | 311.6964 | 0 |
| confirm | 100 | 5 | 200 | 50.582 | 8000/8000 | 100.000 | 158.1590 | 0 |

El mejor punto confirmado con 100 % de acierto es **attempts=50,
train=5, 311.6964 bytes/s** (8000/8000, IC95
99,952–100). Los errores de los puntos rápidos se reparten por los bits 0–6
(bit 0: 779, bit 1: 789, bit 2: 705, bit 3: 438, bit 4: 784, bit 5: 1192, bit 6: 899, bit 7: 0); el bit 7, que siempre es 0 en el secreto ASCII, no falla en estas
medidas. El barrido de train con attempts=100 da 0/800 con train=1, 271/800 con
train=2 y 800/800 desde train=3. Las cifras de la Fase 4 (21,0 bytes/s) usan
200 repeticiones y se mantienen como referencia de tasa; las de la Fase 19
sirven para comparar puntos de ajuste a frecuencia fija.

## 7. Lo que explican los contadores (perf)

`perf stat` se ejecutó con `perf_event_paranoid=-1` (restaurado a 4 al final)
sobre `bin/e3_sweep --variant ...` y `bin/e3_sweep_slh --variant slh`, 200.000
iteraciones × 5 repeticiones × 1 bloque, 4 KiB y 64 MiB, W=0 y W=8, `inrange`.
Eventos: `cycles`, `instructions`, `branch-misses`, `cache-misses`,
`stalled-cycles-frontend` y `l2_fill_pending.l2_fill_busy`; `stalled-cycles-backend`
no está soportado en esta CPU. La tabla siguiente resume W=0 y W=8:

| array KiB | W | variante | ciclos/iter | instruc/iter | IPC | fallos pred/iter | fallos caché/iter | L2 fill/ciclo |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | baseline | 258.4 | 151.4 | 0.586 | 2.57 | 1.44 | 0.453 |
| 4 | 8 | baseline | 271.7 | 191.7 | 0.706 | 2.57 | 1.40 | 0.453 |
| 65536 | 0 | baseline | 751.1 | 1173.9 | 1.563 | 7.60 | 3.17 | 0.362 |
| 65536 | 8 | baseline | 867.9 | 1214.1 | 1.399 | 7.62 | 3.20 | 0.452 |
| 4 | 0 | lfence | 272.5 | 150.7 | 0.553 | 2.57 | 1.32 | 0.449 |
| 4 | 8 | lfence | 294.5 | 192.8 | 0.655 | 2.56 | 1.04 | 0.423 |
| 65536 | 0 | lfence | 1171.9 | 1173.0 | 1.001 | 7.63 | 3.19 | 0.567 |
| 65536 | 8 | lfence | 1210.7 | 1214.5 | 1.003 | 7.63 | 3.19 | 0.558 |
| 4 | 0 | mask | 253.5 | 152.6 | 0.602 | 2.56 | 1.65 | 0.432 |
| 4 | 8 | mask | 254.3 | 194.7 | 0.765 | 2.56 | 1.12 | 0.421 |
| 65536 | 0 | mask | 740.6 | 1174.2 | 1.586 | 7.61 | 3.04 | 0.362 |
| 65536 | 8 | mask | 880.0 | 1215.8 | 1.382 | 7.60 | 3.29 | 0.460 |
| 4 | 0 | slh | 340.6 | 184.9 | 0.543 | 2.57 | 4.05 | 0.480 |
| 4 | 8 | slh | 287.9 | 200.8 | 0.697 | 2.57 | 4.04 | 0.488 |
| 65536 | 0 | slh | 813.6 | 970.0 | 1.192 | 7.60 | 5.67 | 0.395 |
| 65536 | 8 | slh | 854.5 | 987.8 | 1.156 | 7.62 | 5.92 | 0.417 |

Lectura:

- **LFENCE a 64 MiB y W=0** hace casi el mismo número de instrucciones que
  baseline (1173 frente a 1174 por iteración), pero pasa de 751 a 1172 ciclos
  por iteración y el IPC cae de 1,56 a 1,00. Los fallos de predicción son
  idénticos (7,6/iteración) y los de caché también (3,2 frente a 3,0): LFENCE
  no elimina fallos de predicción; **serializa** y reduce el paralelismo. En
  `l2_fill_per_cycle` se ve más actividad por ciclo (0,57 frente a 0,36), que
  encaja con que las cargas se atienden más despacio y se solapan menos.
- **La máscara** añade muy pocas instrucciones (1174 frente a 1174) y conserva
  el IPC (1,59 frente a 1,56): no serializa; su coste nulo o pequeño en 64 MiB
  viene de que el chequeo aritmético es casi gratis cuando el acceso ya está
  dominado por la memoria. A 4 KiB, donde el bucle es corto y el IPC es bajo
  (0,59), la máscara no dispara el coste (253,5 ciclos frente a 258,4).
- **SLH a 64 MiB** tiene menos instrucciones por iteración (970 frente a 1174)
  porque el compilador optimiza distinto, pero el IPC cae a 1,19 y hay más
  fallos de caché (5,67 frente a 3,17): el coste intermedio (813,6 ciclos)
  encaja con su sobrecoste medido.
- **El patrón por W** (tabla completa en `perf_counters_f14.csv`) confirma que
  LFENCE penaliza sobre todo cuando W=0 y el trabajo dependiente no oculta la
  latencia; con W=8 el bucle tiene más trabajo y el IPC de LFENCE se acerca al
  de baseline. La máscara, en cambio, no muestra ese precipicio con W=0.

En resumen: el coste de LFENCE es un coste de **serialización y pérdida de
paralelismo**, no de instrucciones; el de la máscara es instruccional pero muy
pequeño; el de SLH combina más accesos y un IPC menor.

## 8. Compilador y SLH

Estudio de GCC sobre el bucle E3 (`bin/e3_sweep`, flags habituales más
`-fno-if-conversion*`, `objdump` en `data/derived/ampliacion/asm_e3_sweep_gcc_*_f7.txt`):

| compilador | optimización | máscara presente | mediana % | mín % | máx % |
|---|---|---|---|---|---|
| gcc | -O0 | si | 6.73 | -25.45 | 17.25 |
| gcc | -O2 | si | 1.10 | -12.64 | 29.41 |
| gcc | -O3 | si | -0.00 | -13.01 | 28.66 |

La máscara está presente en los tres niveles (en E3 se escribe en ensamblador
en línea para evitar que el compilador deduzca la rama; en E2 la versión naïve
se convierte en `cmovae`). El sobrecoste mediano baja al optimizar: el código
no protegido mejora más que la máscara. Clang 18.1.3 con SLH se midió en la
Fase 13 (sección 3): coste intermedio y eficacia 0/8000. El detalle del asm de
SLH está en `data/derived/ampliacion/` y en `results.md` (Fase 13).

## 9. Mapa de caché, línea y heatmaps

El barrido fino de E1 (`cache_map_f8.csv`, 43 tamaños de 4 KiB a 256 MiB) y su
detección de saltos da:

| nivel | de KiB | a KiB | ciclos antes | ciclos después | salto |
|---|---|---|---|---|---|
| L1d | 32.0 | 40.0 | 2.1280 | 6.2996 | 2.96 |
| L2 | 512.0 | 640.0 | 12.2205 | 16.4220 | 1.34 |
| L3 | 16384.0 | 20480.0 | 90.5986 | 126.0510 | 1.39 |

Los tres primeros grupos corresponden a L1d, L2 y L3. El barrido de stride
(`e1_stride`, array de 128 KiB, 2.000.000 accesos, 10 repeticiones, frecuencia
fija 2,3 GHz) da:

| stride B | ciclos/acceso | fallos L1 % | fallos caché/acceso |
|---|---|---|---|
| 8 | 4.107 | 6.22 | 0.0476 |
| 16 | 4.138 | 12.28 | 0.0722 |
| 32 | 4.215 | 24.44 | 0.1267 |
| 64 | 4.252 | 48.68 | 0.1908 |
| 128 | 5.323 | 48.73 | 8.6788 |
| 256 | 5.311 | 48.76 | 4.9198 |
| 512 | 5.389 | 48.72 | 3.6541 |
| 1024 | 5.638 | 49.87 | 1.8962 |

El tamaño de línea detectado es **64 bytes**: los fallos de L1 pasan de 24,4 %
a 48,7 % entre 32 y 64 B, y la latencia en ciclos permanece casi plana hasta
64 B (4,1–4,3) y sube a 5,3 ciclos al pasar a 128 B. La asociatividad **no se estima**: haría
falta un test de conjuntos de conflicto con direcciones que colisionen en el
mismo conjunto. Los heatmaps (`heatmap_baseline_f9.png`, `heatmap_lfence_f9.png`,
`heatmap_mask_f9.png`) muestran el coste base en ns y el sobrecoste porcentual por
W × predictibilidad × array; el patrón de LFENCE es mucho más alto y dependiente
de W, mientras que la máscara se mantiene cerca de cero.

## 10. Efecto de las mitigaciones del kernel (solo estado ON)

Se midió el estado actual del portátil, con las mitigaciones activas. El volcado
de vulnerabilidades dice:

`spectre_v1: Mitigation: usercopy/swapgs barriers and __user pointer sanitization`

E2 con 50 repeticiones (2000 bytes por variante) y umbral 138:

| estado | variante | aciertos/total | % correcto | IC95 |
|---|---|---|---|---|
| ON | baseline | 2000/2000 | 100.000 | [99.808; 100.000] |
| ON | lfence | 0/2000 | 0.000 | [0.000; 0.192] |
| ON | mask | 0/2000 | 0.000 | [0.000; 0.192] |

E3 con el barrido v2 completo (medianas de ciclos/iteración y rango de
sobrecoste):

| array KiB | variante | ciclos/iter mediana | sobrecoste % (mín a máx) |
|---|---|---|---|
| 4.0 | baseline | 11.47 | - |
| 4.0 | lfence | 19.96 | 18.32 a 216.75 |
| 4.0 | mask | 11.23 | -20.05 a 28.98 |
| 65536.0 | baseline | 69.25 | - |
| 65536.0 | lfence | 291.63 | 9.03 a 809.98 |
| 65536.0 | mask | 71.08 | -1.80 a 25.19 |

Estos valores son coherentes con la campaña normal: baseline acierta el 100 %,
LFENCE y máscara no aciertan ninguno, y LFENCE sigue siendo mucho más cara que
la máscara. **No hay comparación ON/OFF**: el usuario indicó que no se probara
con `mitigations=off`, así que no se editó GRUB ni se reinició; el portátil
quedó con las mitigaciones activas y el volcado lo confirma.

## 11. Límites y trabajo abierto

- **OFF no medido.** No se puede afirmar si las mitigaciones del kernel cambian
  la tasa de baseline o el coste de las defensas; solo se midió ON.
- **Asociatividad no estimada.** El barrido de stride mide el tamaño de línea
  (64 B), pero no el número de vías ni conflictos de conjunto.
- **Frecuencia y TSC.** La frecuencia se midió con `core_freq` y el TSC con
  `tsc_freq`; las comparaciones en ns dependen de esa calibración (2295,654 MHz)
  y de que el TSC sea constante.
- **Una máquina.** Todo es un Ryzen 5 PRO 5675U; no se generaliza a Intel, a
  otras generaciones ni a otros sistemas operativos.
- **E2 con umbral único y repeticiones limitadas.** La tasa 0 % de las defensas
  es una cota observada con 200 repeticiones y umbral 138; con más repeticiones
  podría aparecer un falso positivo. El 0 % no demuestra invulnerabilidad.
- **Medidas de E3 con un solo diseño v2.** Se corrigió el artefacto de primera
  medida y se comparó con v1, pero no se probaron otros evict_bytes ni otras
  longitudes de array.
- **SLH solo con clang 18.1.3 y GCC habitual.** No se probaron otras versiones
  ni otros flags de optimización.
- **PoC ilustrativa.** La PoC del Anexo B de la memoria sigue siendo cualitativa;
  las tasas de este informe son las del E2 de este repositorio.
- **Datos de entrega intactos.** `main` y las etiquetas `entrega-*` no se
  tocaron; este trabajo vive en la rama `ampliacion`.

## 12. Cómo se reproduce

Cada fase tiene su sesión y sus comandos en `resultados.md`. Las figuras se
regeneran con `python3 analysis/ampliacion.py phaseN` (o `phase16`/`phase19`/
`phase20`); los derivados van a `data/derived/ampliacion/` y las figuras a
`figures/ampliacion/`. `sysctl kernel.perf_event_paranoid` se dejó en 4, el
gobernador en `powersave` (400 MHz–4.39 GHz), `vm.nr_hugepages=0` y las
mitigaciones activas. La rama `ampliacion` contiene los commits por fase; `main`
sigue en `cf4778a`.
