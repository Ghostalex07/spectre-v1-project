# Spectre V1: ejecución especulativa, predicción de saltos y canales laterales en caché

> **Documento histórico.** Borrador intermedio anterior a la memoria final. Algunas cifras y estados (`PENDIENTE`, `[COMPLETAR]`) están superados. La versión válida es `report/entrega/memoria.pdf`.

**Borrador de memoria final — `[REVISAR]`**

**Integrantes:** Alejandro Blanco, Alejandro Gonzalo y Daniel del Molino

**Asignatura:** Arquitecturas de Computadores Avanzadas

**Universidad:** UNIE Universidad

**Curso:** 2026–2027

---

## Resumen

Este trabajo estudia cómo la predicción de saltos y la ejecución especulativa pueden producir una filtración de información observable a través de la caché, y evalúa el coste de dos mitigaciones de Spectre V1 —`LFENCE` y enmascarado de índices— en dos microarquitecturas AMD. La experimentación se centra en la caracterización de la caché (E1) y en el sobrecoste de las mitigaciones (E3); el mecanismo de explotación se aborda de forma documental y mediante un modelo conceptual (E2), no como un ataque real. Se han utilizado un Ryzen 5 PRO 5675U (Zen 3, Cezanne) y un Ryzen 5 PRO 4650G (Zen 2, Renoir), con dos sesiones en el 4650G y cuatro en el 5675U, de las cuales tres son válidas y una queda excluida. E1 mide latencias con `clflush` y `rdtscp`, con resolución efectiva de unos 10 ns; el *pointer chasing* proporciona latencias por nivel en ciclos TSC, nanosegundos y ciclos de núcleo aproximados. E3 barre 8 niveles de trabajo × 4 predictibilidades × 2 tamaños de array = 64 condiciones, con dos variantes (`LFENCE` y máscara) por condición. Los resultados muestran que `LFENCE` tiene un sobrecoste mediano muy superior al enmascarado en las condiciones estudiadas, con una fuerte dependencia de la carga y de la microarquitectura. El enmascarado no queda siempre cerca del ruido: en el 5675U tiene un coste apreciable y dependiente de W. El trabajo no demuestra la eficacia real de las mitigaciones frente a un atacante: esa parte se argumenta con el ensamblador, el modelo y la literatura, y se declara como limitación.

**Palabras clave:** Spectre V1, ejecución especulativa, predicción de saltos, caché, `LFENCE`, `array_index_nospec`, TSC.

---

## 1. Introducción

Los procesadores modernos ejecutan instrucciones fuera de orden y especulan sobre el resultado de los saltos para mantener ocupadas sus unidades de ejecución. Cuando la predicción falla, el estado arquitectónico —registros y memoria visibles— se restaura, pero el estado microarquitectónico no desaparece por completo: las líneas cargadas en la caché, las entradas del predictor o del búfer de traducción pueden conservar rastros de la ejecución transitoria. Spectre V1 explota esa diferencia para leer datos que el programa no debería poder leer, usando una comprobación de límites mal predicha y un canal lateral temporal.

La pregunta que guía el trabajo es: **¿cómo provocan la predicción de saltos y la ejecución especulativa una filtración de información observable a través de la caché, y qué coste en rendimiento tienen las mitigaciones de Spectre V1 en distintas microarquitecturas?** La formulación inicial incluía también la eficacia medida como tasa de recuperación. Tras la validación del profesor, la experimentación práctica se centra en E1 y E3, mientras que la eficacia se argumenta con el análisis documental, el ensamblador y el modelo conceptual.

Los objetivos son: describir los mecanismos microarquitectónicos implicados; caracterizar la jerarquía de caché en dos microarquitecturas AMD; medir el sobrecoste de `LFENCE` y del enmascarado de índices; y discutir qué se puede y qué no se puede concluir con los datos disponibles.

El alcance se limita a Spectre V1 en un único proceso, sobre Linux x86-64, con mitigaciones de software. Quedan fuera Meltdown, Spectre V2, ataques entre procesos, ataques al kernel y el análisis de mitigaciones hardware, que solo se mencionan como contexto. La propuesta original y la respuesta del profesor se conservan en [`docs/propuesta-y-validacion.md`](../docs/propuesta-y-validacion.md).

---

## 2. Adaptación de la propuesta

La propuesta inicial se mantuvo en su marco general, pero la experimentación se reorientó para responder a la observación del profesor de centrarse en la caché y en el impacto de las mitigaciones sobre el rendimiento, dejando el mecanismo de explotación en el análisis documental y la simulación conceptual.

| Elemento de la propuesta | Decisión | Motivo |
|---|---|---|
| Pregunta de investigación | Se mantiene, con matiz: la eficacia se argumenta; el coste se mide | La tasa de recuperación en hardware no es un resultado principal |
| Objetivo general | Se mantiene | Explicar el mecanismo y medir el coste |
| Objetivo específico 1 (fundamentos) | Se mantiene y se amplía con TSC y validez de sesiones | La comparación entre máquinas necesita normalización |
| Objetivo específico 2 (reproducción) | Se sustituye por análisis documental + modelo conceptual; la PoC hardware queda como anexo ilustrativo | Indicación del profesor de centrar la experimentación en caché y coste |
| Objetivo específico 3 (eficacia y coste) | Se mantiene el coste; la eficacia se argumenta con asm, modelo y literatura | No se dispone de una medida de eficacia comparable entre máquinas |
| E1 (latencia de caché) | Se amplía con calibración, `pointer chasing`, temporizador y frecuencia TSC | Es la parte experimental principal |
| E2 (prueba de concepto) | Pasa a modelo conceptual y documentación; hardware opcional en anexo | Se prioriza lo que se puede medir y comparar |
| E3 (mitigaciones) | Se centra en sobrecoste; barrido de W, predictibilidad y tamaño de array | Permite ver la dependencia de la carga |
| Variables | Se mantienen latencia, sobrecoste y microarquitectura; las iteraciones de entrenamiento se tratan en el modelo | La tasa de recuperación no es el eje experimental |
| Hipótesis | `LFENCE` tendrá más coste que el enmascarado, con dependencia microarquitectónica | La hipótesis de eficacia no se contrasta con una tasa de recuperación |
| Plan alternativo | Si el sobrecoste cae dentro del ruido, se documenta y no se fuerza una conclusión | La ausencia de diferencia no implica ausencia de efecto |
| Entorno | Dos AMD nativas, Linux, sin VM en la comparación principal | Se cumple el mínimo de dos microarquitecturas |

La observación del profesor sobre la ausencia de comportamiento observable se incorpora explícitamente en la discusión y en las limitaciones: un resultado `0/N` o un intervalo que cruza cero no demuestra imposibilidad.

---

## 3. Fundamentos

### 3.1. Pipeline, ejecución fuera de orden y predicción

Un procesador superescalar divide la ejecución en etapas y puede tener varias instrucciones en vuelo. La ejecución fuera de orden permite adelantar instrucciones cuyo resultado aún no depende de otras, pero exige resolver las dependencias y recuperar el estado correcto cuando una predicción falla. La predicción de saltos evita esperar a que se resuelva la condición: el procesador apuesta por un camino y ejecuta especulativamente. Si la apuesta es incorrecta, descarta los resultados arquitectónicos, pero no necesariamente los efectos microarquitectónicos.

### 3.2. Jerarquía de caché

La caché se organiza en niveles con latencias y capacidades crecientes. L1d es pequeña y rápida; L2 es mayor y más lenta; L3 se comparte entre núcleos o complejos. En el Ryzen 5 PRO 4650G (Zen 2, Renoir), la L3 se reparte en dos CCX de cuatro núcleos, con 4 MiB por CCX [7] §2.6.4; en el Ryzen 5 PRO 5675U (Zen 3, Cezanne), el CCX reúne ocho núcleos y la L3 de 16 MiB es unificada para ese CCX [8] §2.6.4. Esta diferencia es relevante para interpretar las mesetas: no se puede comparar la “L3” de dos máquinas sin mirar su topología.

### 3.3. Estado arquitectónico y microarquitectónico

El estado arquitectónico es el que define el programa: registros, memoria, flags. El estado microarquitectónico incluye cachés, predictores, búferes y otros recursos internos. Spectre V1 explota el hecho de que la recuperación arquitectónica no borra necesariamente el rastro microarquitectónico.

### 3.4. TSC y medida del tiempo

`rdtscp` lee el *Time Stamp Counter*. En x86-64 el TSC avanza a una frecuencia de referencia que no tiene por qué coincidir con la frecuencia instantánea del núcleo. Por eso los ciclos TSC no son comparables entre máquinas sin normalizar. La frecuencia TSC se estima con `rdtsc` y `CLOCK_MONOTONIC_RAW`; en este trabajo se midió 2295,682318 MHz en el 5675U y 3693,043198 MHz en el 4650G. La conversión a nanosegundos es `ciclos_TSC / (MHz/1000)`. La conversión a ciclos de núcleo es aproximada y depende de un supuesto: L1d = 4 ciclos. Para Zen 3, la guía de EPYC 7003 da 4 ciclos para enteros con direccionamiento simple, que es el que usa el *pointer chasing* (`[reg]`) [8] §2.6.2; para Zen 2, [7] §2.6.2/§2.12. Sigue siendo un supuesto de conversión, no un resultado.

---

## 4. Spectre V1: mecanismo documental

### 4.1. Secuencia del ataque

El ejemplo mínimo de Spectre V1 tiene una función víctima con una comprobación de límites:

```c
if (x < array1_size) {
    temp &= array2[array1[x] * 512];
}
```

El atacante entrena el predictor con valores válidos de `x`, de forma que el salto se predice “tomado”. Después ejecuta con un `x` fuera de rango. La comprobación es verdadera en el camino especulativo, pero falsa en la ejecución arquitectónica; el acceso a `array1[x]` se realiza transitoriamente y carga en caché una línea de `array2` que depende del byte secreto. El estado arquitectónico se descarta, pero la línea queda en caché. Flush+Reload mide el tiempo de acceso a las 256 líneas candidatas y elige la más rápida.

### 4.2. Ensamblador y mitigaciones

La variante base conserva un salto condicional real (`cmp` + `jb`) y no un `cmov`; si el compilador convierte la comprobación en una selección sin salto, el ejemplo deja de ser representativo. Para evitarlo se compila con `-fno-if-conversion -fno-if-conversion2`, que actúan sobre el `baseline` y no sobre la máscara. La variante `LFENCE` introduce una barrera de serialización después de la comprobación y antes del acceso.

El episodio de la máscara fue distinto. Con la máscara escrita en C dentro del `if`, el compilador razonaba que dentro de la rama `x < limit` siempre se cumple y eliminaba el `and`; el binario dejaba de contener la mitigación. La solución fue implementarla con ensamblador en línea (`cmp` + `sbb` + `and`), como hace el kernel de Linux con `array_index_nospec` en x86 [4]. En el ensamblador final, `load_mask` conserva el `cmp` + `jb` de la guarda y, dentro, un `cmp` + `sbb` + `and`; no contiene `LFENCE`. El mnemónico real del salto es `jb`, no `jbe`. La comparación de secuencias (`cmp`, `jb`, `sbb`, `and`) se documenta como parte del análisis, no como una receta universal.

`LFENCE` no es una barrera de especulación en todos los procesadores de la misma forma. En AMD, Linux activa el bit de serialización de LFENCE mediante un MSR cuando el procesador lo soporta [12]; en Intel es serializante por diseño [6]. La guía de AMD describe la mitigación G-2 (bit 1 del MSR `C001_1029`) y V1-3 [5]. `array_index_nospec` es la alternativa del kernel de Linux para enmascarar índices [4]. El trabajo no mide la eficacia real de estas mitigaciones; solo su coste y su presencia en el ensamblador.

---

## 5. Modelo conceptual

`analysis/simulate_spectre.py` modela el predictor de 2 bits, el array de 16 posiciones, el secreto, la ejecución transitoria y el rastreo en caché con `Flush+Reload`. El modelo recupera el byte en la variante base y no lo recupera con `LFENCE` ni con la máscara. Es un resultado **del modelo**, no una medida de hardware: sirve para explicar la lógica y para comparar variantes de forma reproducible. No modela tiempos reales, frecuencia, microcódigo, topología, predictores comerciales ni eficacia. El detalle está en [`docs/simulation.md`](../docs/simulation.md).

---

## 6. Metodología

### 6.1. Máquinas

| `machine_id` | CPU | Microarquitectura | Familia/modelo/stepping | Microcódigo | Cachés | Kernel | GCC |
|---|---|---|---|---|---|---|---|
| `ryzen5pro5675u` | Ryzen 5 PRO 5675U | Zen 3 / Cezanne | 25/80/0 | `0xa500014` | L1d 192 KiB; L2 3 MiB; L3 16 MiB | 6.8.0-149 | 11.4 |
| `ryzen5pro4650g` | Ryzen 5 PRO 4650G | Zen 2 / Renoir | 23/96/1 | `0x8600106` | L1d 192 KiB; L2 3 MiB; L3 8 MiB (2×4 MiB) | 7.2.15 | 11.4 |

Ambas son nativas. La ficha completa está en [`docs/machines.md`](../docs/machines.md).

### 6.2. E1: calibración, jerarquía y temporizador

E1 calibración mide accesos con `clflush` y `rdtscp`; el umbral se elige en el valle del histograma de cada máquina, no se copia. E1 jerárquico usa *pointer chasing* con un ciclo de Sattolo para recorrer un array de tamaño conocido; cada carga depende de la anterior, de modo que la latencia se mide sin paralelismo. Se usan 33 tamaños de 4 KiB a 256 MiB y 30 repeticiones. E1 temporizador mide el coste de `rdtscp` y sirve para interpretar la resolución; no se resta de las medidas.

La frecuencia TSC se mide con `src/tsc_freq.c`: `rdtsc` y `CLOCK_MONOTONIC_RAW` al principio y al final de un intervalo de 1 s, 20 repeticiones, fijado a una CPU. La resolución efectiva de E1 se estima con el máximo común divisor de las diferencias entre valores distintos de `cycles`: 37 tics en el 4650G y 23 en el 5675U, equivalentes a 10,02 ns en ambos casos. Por eso la mediana de un acierto está cuantizada y no se interpreta como latencia exacta de L1d.

### 6.3. E3: barrido de mitigaciones

E3 ejecuta un bucle con la función vulnerable en tres variantes (`baseline`, `lfence`, `mask`) y barre `W` (0, 1, 2, 4, 8, 16, 32, 64), predictibilidad (`inrange`, `random_p1`, `random_p10`, `random_p50`) y tamaño de array (4 KiB y 64 MiB), con 15 bloques y 3 repeticiones. El sobrecoste se calcula frente al baseline de la misma condición, con IC95 por bloques emparejados. No se comparan ciclos absolutos entre máquinas ni se agrega un único porcentaje por máquina.

### 6.4. Protocolo y validez

Las sesiones se ejecutan en Linux nativo, con afinidad a un núcleo físico, hermano SMT documentado, gobernador registrado y ficha de entorno. La validez se decide por la meseta de L1d de E1 jerárquico: una sesión es válida si su meseta no difiere más del 3 % de la mediana de las sesiones de esa máquina, además de que los scripts terminen sin errores. Los logs de frecuencia en reposo se conservan como información, no como criterio: con `powersave` no reflejan la frecuencia durante la medida. La sesión `20261124-200944` del 5675U queda excluida de los resultados principales (`data/excluded_sessions.txt`). La tabla completa está en [`docs/metrics.md`](../docs/metrics.md).

### 6.5. Estadística y reproducibilidad

Se usan medianas, p5, p95 e IC95 bootstrap. Para E3 se remuestrean bloques emparejados, no observaciones individuales. Los datos crudos, scripts, flags, versión de GCC, kernel, microcódigo y mitigaciones se conservan en el repositorio. Las figuras y tablas se regeneran con `make figures`; la validación de fichas se hace con `make validate`.

---

## 7. Resultados E1

### 7.1. Calibración

| Máquina | Umbral | Hit mediana | Miss mediana |
|---|---:|---:|---:|
| 5675U | 138 | 46 | 276 |
| 4650G | 222 | 74 | 481 |

El umbral separa los dos modos en cada máquina. La diferencia entre máquinas ya anticipa que los ciclos TSC no son directamente comparables: 46 tics en el 5675U y 74 en el 4650G son, en ambos casos, dos pasos de la resolución del TSC. Con pasos de 23 y 37 tics respectivamente, ambos equivalen a unos 20 ns: es el mismo tiempo medido con la misma resolución, no una diferencia de latencia de acierto. La latencia por nivel se mide con *pointer chasing* (sección 7.2).

### 7.2. Mesetas y conversión

La tabla principal está en [`report/e1_zen2_vs_zen3.md`](../report/e1_zen2_vs_zen3.md). Los valores de L1d fijan la escala; L2, L3 y memoria son las conversiones que se interpretan. **L1d = 4 ciclos es una referencia supuesta**, no un resultado: en Zen 3 la guía da 4 ciclos para enteros con direccionamiento simple [8] §2.6.2, que es el usado por el *pointer chasing*; en Zen 2, [7] §2.6.2/§2.12.

| Máquina | Nivel | Ciclos TSC | ns | Ciclos núcleo aprox. | Frec. núcleo implícita |
|---|---|---:|---:|---:|---:|
| 4650G (Zen 2) | L1d | 3,49 | 0,95 | 4,00 | 4,23 GHz |
| 4650G | L2 | 10,27 | 2,78 | 11,77 | — |
| 4650G | L3 (4 MiB/CCX) | 35,60 | 9,64 | 40,79 | — |
| 4650G | Memoria | 463,03 | 125,38 | 530,49 | — |
| 5675U (Zen 3) | L1d | 2,13 | 0,93 | 4,00 | 4,32 GHz |
| 5675U | L2 | 6,72 | 2,93 | 12,63 | — |
| 5675U | L3 (4–6 MiB) | 28,15 | 12,26 | 52,91 | — |
| 5675U | Memoria | 274,75 | 119,68 | 516,47 | — |

La estimación de L2 del 5675U (12,63 ciclos) queda por encima del mínimo documentado de 12 [8] §2.6.3; la del 4650G (11,77) queda en el entorno de ese mínimo [7] §2.6.3, con la incertidumbre de la conversión.

La L3 del 5675U baja de 30,264 ciclos en la ventana antigua (4–12 MiB) a 28,148 en la ventana limitada (4–6 MiB). La diferencia es coherente con que la ventana antigua incluye fallos de TLB además de fallos de caché. En Zen 3, la guía de EPYC 7003 da 2048 entradas de L2 DTLB para páginas de 4 KiB [8] §2.7.2, es decir, 8 MiB; eso respalda el límite de 6 MiB y explica que el escalón de la curva del 5675U aparezca entre 8 y 12 MiB, antes de los 16 MiB de L3. Para Zen 2, [7] §2.7.2 también documenta 2048 entradas de L2 DTLB para 4 KiB, es decir, 8 MiB. El 4650G mantiene la ventana 1–3 MiB porque su L3 por CCX es de 4 MiB.

Las curvas completas por tamaño están en [`data/derived/e1_l3_curve.csv`](../data/derived/e1_l3_curve.csv), calculadas con las sesiones canónicas. En el 4650G la latencia se mantiene en 31,7–47,0 ciclos hasta 3 MiB y salta a 91,5 ciclos en 4 MiB y 315,1 en 6 MiB: el núcleo solo ve rápida la L3 de su CCX (4 MiB), no los 8 MiB totales. En el 5675U se mantiene en 23,3–32,8 ciclos hasta 8 MiB y el salto fuerte aparece entre 8 y 12 MiB (93,3 ciclos); a 16 MiB ya está en 158,3 ciclos, cerca del comportamiento de memoria. El escalón no es un corte exacto en 16 MiB, pero sí muestra una L3 útil mucho mayor que la del 4650G. Las figuras son [`figures/e1_hierarchy_ryzen5pro4650g.png`](../figures/e1_hierarchy_ryzen5pro4650g.png) y [`figures/e1_hierarchy_ryzen5pro5675u.png`](../figures/e1_hierarchy_ryzen5pro5675u.png). Los histogramas de calibración son [`figures/e1_ryzen5pro4650g.png`](../figures/e1_ryzen5pro4650g.png) y [`figures/e1_ryzen5pro5675u.png`](../figures/e1_ryzen5pro5675u.png); el coste del temporizador, [`figures/e1_ryzen5pro4650g_timer.png`](../figures/e1_ryzen5pro4650g_timer.png) y [`figures/e1_ryzen5pro5675u_timer.png`](../figures/e1_ryzen5pro5675u_timer.png).

### 7.3. Resolución del TSC

| Máquina | Paso | Equivalente |
|---|---:|---:|
| 4650G | 37 tics | 10,02 ns |
| 5675U | 23 tics | 10,02 ns |

La resolución de E1 calibración es suficiente para separar acierto y fallo, pero no para medir la latencia de un acierto. Por eso la latencia por nivel se mide con *pointer chasing*, que promedia millones de cargas. El coste del temporizador se publica aparte y no se resta.

---

## 8. Resultados E3

La tabla completa está en [`report/e3_cross_machine.md`](../report/e3_cross_machine.md). Se reproduce una selección para W = 0, 8 y 64, predictibilidad `inrange`, con IC95 por bloques emparejados.

| W | Array | Máquina | LFENCE | Mask |
|---:|---:|---|---:|---:|
| 0 | 4 KiB | 5675U | +208,78 % [207,02; 211,71] | +7,39 % [7,04; 9,11] |
| 0 | 4 KiB | 4650G | +177,29 % [172,66; 178,84] | +0,07 % [−1,61; 2,01] |
| 0 | 64 MiB | 5675U | +424,56 % [350,04; 438,21] | +3,09 % [−0,18; 8,73] |
| 0 | 64 MiB | 4650G | +553,09 % [551,21; 553,87] | +1,55 % [0,92; 1,92] |
| 8 | 4 KiB | 5675U | +199,56 % [198,35; 200,47] | +22,43 % [22,16; 22,79] |
| 8 | 4 KiB | 4650G | +228,08 % [226,86; 228,85] | +10,03 % [9,70; 11,75] |
| 8 | 64 MiB | 5675U | +145,70 % [130,97; 162,98] | +12,48 % [5,96; 20,14] |
| 8 | 64 MiB | 4650G | +169,54 % [169,01; 170,03] | +4,66 % [4,42; 4,93] |
| 64 | 4 KiB | 5675U | +45,94 % [45,71; 46,21] | +2,14 % [2,02; 2,24] |
| 64 | 4 KiB | 4650G | +34,46 % [34,35; 34,53] | +1,99 % [1,93; 2,05] |
| 64 | 64 MiB | 5675U | +13,80 % [11,74; 16,38] | +0,97 % [−1,22; 2,91] |
| 64 | 64 MiB | 4650G | +22,34 % [22,10; 22,73] | +0,96 % [0,81; 1,20] |

Con W = 0, el array grande eleva el sobrecoste de `LFENCE`: +424,56 % frente a +208,78 % en el 5675U y +553,09 % frente a +177,29 % en el 4650G. La interpretación coherente con el funcionamiento documentado de `LFENCE` es que la barrera impide solapar los fallos de caché y se pierde paralelismo de memoria; no es una medida directa de esa causa. Con W = 8 y W = 64 ocurre lo contrario en términos relativos: la latencia de memoria domina el baseline y el sobrecoste porcentual de `LFENCE` baja (por ejemplo, +145,70 % y +13,80 % en el 5675U con 64 MiB). La previsibilidad también importa: con W = 0, 4 KiB y `random_p50`, `LFENCE` baja a +24,31 % en el 5675U y a +28,80 % en el 4650G, frente a +208,78 % y +177,29 % con `inrange`; el baseline ya paga más latencia de memoria.

La máscara **no** queda siempre cerca del ruido: en el 5675U cuesta +7,39 % en W = 0 con 4 KiB y +22,43 % en W = 8 con 4 KiB, frente a +0,07 % y +10,03 % en el 4650G; con 64 MiB, W = 0, los valores son +3,09 % y +1,55 %. Su IC cruza cero en algunas condiciones, pero no en todas. No se observa una superioridad universal de una máquina: el orden depende de W, del array y de la variante. El barrido completo permite ver la dilución del coste cuando el bucle hace más trabajo.

La figura `figures/compare_e3_conditions.png` resume el sobrecoste frente a W por máquina, variante y tamaño de array; `figures/e3_sweep_ryzen5pro4650g_overhead_vs_work.png` y `figures/e3_sweep_ryzen5pro5675u_overhead_vs_work.png` muestran el detalle por máquina.

---

## 9. Discusión

### 9.1. L3 por CCX frente a L3 unificada

La diferencia entre 4650G y 5675U no se explica solo por “tener más o menos L3”. En Zen 2, el 4650G tiene dos CCX de cuatro núcleos con 4 MiB de L3 por CCX; cada núcleo solo ve rápida la L3 de su CCX, no los 8 MiB totales. La curva lo muestra: la latencia se mantiene en la meseta hasta 3–4 MiB y salta entre 4 y 6 MiB. En Zen 3, el 5675U tiene un CCX de ocho núcleos con 16 MiB unificadas [8] §2.6.4; su curva se mantiene baja hasta 8 MiB y el escalón fuerte aparece entre 8 y 12 MiB, con 16 MiB ya en memoria. La organización del 4650G está documentada en [7] §2.6.4.

Es un compromiso de diseño: el 5675U ofrece cuatro veces más L3 por CCX (16 MiB frente a 4 MiB), lo que supone el doble por núcleo si se reparte linealmente (2 frente a 1 MiB), a cambio de una latencia de L3 de 12,26 ns frente a 9,64 ns en la ventana comparable, un 27 % más. Las propias guías de AMD documentan ese compromiso: 4 núcleos por CCX y una media de 39 ciclos en Zen 2 [7] §2.6.4, frente a 8 núcleos por CCX y 46 ciclos en Zen 3 [8] §2.6.4.

| Microarquitectura | L3 documentada | L3 medida | Diferencia |
|---|---:|---:|---:|
| Zen 2 (4650G) | 39 ciclos [7] §2.6.4 | 40,79 ciclos | +4,6 % |
| Zen 3 (5675U) | 46 ciclos [8] §2.6.4 | 52,91 ciclos | +15,0 % |

La medición de Zen 2 casi coincide con la media documentada; la de Zen 3 queda por encima. Las posibles causas son las ya enumeradas —el supuesto L1d = 4 ciclos, efectos residuales del TLB y la frecuencia de la parte no núcleo en un portátil—, sin que los datos permitan afirmar cuál domina. Las cifras medidas están en [`report/e1_zen2_vs_zen3.md`](../report/e1_zen2_vs_zen3.md). La estimación de L3 del 5675U (~52,9 ciclos) queda por encima de la media documentada de 46 ciclos [8] §2.6.4; no se fuerza la coincidencia. Posibles causas, sin afirmar ninguna: el supuesto L1d = 4 ciclos, efectos residuales del TLB y la frecuencia de la parte no núcleo en un procesador de portátil. La ventana de 6 MiB y la meseta de 4–6 MiB del 5675U evitan mezclar caché con TLB; el dato de 2048 entradas × 4 KiB = 8 MiB está documentado para Zen 3 [8] §2.7.2 y Zen 2 [7] §2.7.2.

### 9.2. `LFENCE` frente a máscara

La hipótesis principal se confirma: `LFENCE` es mucho más caro que el enmascarado en todas las condiciones medidas. Pero aparecen matices no previstos. El enmascarado tiene un coste apreciable y dependiente de la microarquitectura y de W: +7,39 % y +22,43 % en el 5675U frente a +0,07 % y +10,03 % en el 4650G para W = 0 y W = 8 con 4 KiB. No se puede decir que quede “cerca del ruido” en Zen 3. La diferencia entre Zen 2 y Zen 3 para la máscara queda sin explicar con los datos disponibles; no se atribuye a una causa microarquitectónica concreta.

El sobrecoste de `LFENCE` tampoco es monótono con el tamaño del array: con W = 0 el array grande lo aumenta (pérdida de paralelismo de memoria), mientras que con W = 8 y W = 64 lo reduce en términos relativos porque la latencia de memoria domina el baseline. Esta lectura es coherente con la documentación de `LFENCE`, no una medida directa de su causa.

### 9.3. El compilador y la máscara

El episodio de la máscara eliminada por el compilador es relevante: una mitigación en el código fuente no garantiza una mitigación en el binario. Con la máscara escrita en C dentro del `if`, el compilador razonaba que dentro de la rama `x < limit` siempre es cierta y eliminaba el `and`; la solución fue implementarla con ensamblador en línea `cmp` + `sbb` + `and`, como hace el kernel con `array_index_nospec` en x86 [4]. En `docs/asm/e3_sweep.asm`, `load_mask` conserva la guarda `cmp` + `jb` y dentro ejecuta `cmp` + `sbb` + `and`, sin `LFENCE`; el salto real es `jb`, no `jbe`.

Esto es distinto de `-fno-if-conversion` y `-fno-if-conversion2`, que se aplican al `baseline` para que conserve el salto condicional en lugar de convertirlo en `cmov`. La revisión del ensamblador es parte del método, no un detalle; la variante final se verifica con `objdump`.

### 9.4. Qué se puede y qué no se puede concluir

Se puede concluir que, en estas dos máquinas y con este microbenchmark, `LFENCE` tiene un sobrecoste mayor que la máscara y que el coste depende de la carga. No se puede concluir que una mitigación sea eficaz frente a un atacante real, que una máquina sea “segura” o “insegura”, ni que los resultados se generalicen a Intel, a otras generaciones o a cargas reales. Tampoco se puede afirmar que la máscara no tenga coste: en el 5675U tiene un coste apreciable y dependiente de W, y la diferencia con el 4650G queda sin explicar.

---

## 10. Respuesta a las observaciones del profesor

- **Foco microarquitectónico y compromiso rendimiento/seguridad.** El trabajo se centra en caché, TSC, predictor y coste de mitigaciones; la seguridad se discute desde el mecanismo y la literatura.
- **Procesadores de distintas generaciones.** Se comparan Zen 2 (4650G) y Zen 3 (5675U). No hay Intel; se declara como limitación.
- **Tratamiento estadístico, reproducibilidad y límites.** Se usan medianas, IC bootstrap, bloques emparejados, sesiones y tablas de validez; los scripts y datos están en el repositorio.
- **Ausencia de comportamiento observable.** Se explicita que `0/N`, un IC que cruza cero o una sesión excluida no demuestran imposibilidad. Tampoco lo demuestra que el sistema informe `Mitigation` para `spectre_v1`: las protecciones del kernel son caso a caso y no cubren todos los vectores de V1 [3].
- **Experimentación en caché y coste; mecanismo documental y simulación.** E1 y E3 son la parte experimental; E2 es modelo y documentación.
- **Escenario con hipótesis no confirmadas.** La hipótesis de eficacia no se contrasta con una tasa de recuperación; la de coste se confirma en lo principal (`LFENCE` mucho más caro), pero con matices no previstos: el enmascarado tiene coste apreciable y dependiente de la microarquitectura, y el sobrecoste de `LFENCE` no es monótono con el tamaño del array.

---

## 11. Limitaciones

1. **Dos microarquitecturas, un fabricante.** No hay Intel ni una tercera generación; la comparación es valiosa, pero limitada.
2. **Resolución del TSC.** E1 calibración tiene pasos de ~10 ns; la mediana de hit está cuantizada. La latencia por nivel se obtiene con *pointer chasing*, no con un único acceso.
3. **Frecuencia y gobernador.** Las sesiones no están todas a la misma frecuencia; la validez se decide por L1d, no por la frecuencia en reposo. El 4650G usó `powersave`.
4. **SMT y ruido.** El hermano SMT se documenta, pero no siempre se aísla por completo; hay ruido de sistema.
5. **TLB.** El límite de 6 MiB se apoya en las 2048 entradas de L2 DTLB para 4 KiB de Zen 3 [8] §2.7.2 y Zen 2 [7] §2.7.2 (8 MiB en ambas). El tamaño exacto para otras configuraciones no se generaliza.
6. **Microbenchmarks.** E3 mide un bucle concreto, no una carga real; el sobrecoste no se extrapola sin más.
7. **Eficacia de seguridad.** No se mide una tasa de recuperación comparable; la eficacia se argumenta, no se demuestra experimentalmente. Además, que el kernel informe `Mitigation` para `spectre_v1` no implica ausencia de filtración: la documentación de Linux describe protecciones caso a caso y advierte de que no cubren todos los vectores de V1 [3].
8. **Modelo E2.** El modelo explica la lógica, no la magnitud ni la eficacia real.
9. **Sesiones y exclusiones.** La sesión `20261124-200944` queda excluida por L1d; los logs de frecuencia en reposo no son criterio.
10. **Supuesto de L1d = 4 ciclos.** La conversión a ciclos de núcleo depende de ese supuesto; en Zen 3 la guía da 4 ciclos para direccionamiento simple [8] §2.6.2, y en Zen 2, [7] §2.6.2/§2.12. L1d no es un resultado independiente y la frecuencia de núcleo implícita hereda su incertidumbre.
11. **L3 estimada por encima de la media documentada.** En el 5675U la estimación (~52,9 ciclos) supera la media de 46 ciclos de [8] §2.6.4; no se ha identificado una causa única. Podrían contribuir el supuesto L1d = 4, el TLB residual o la frecuencia de la parte no núcleo, pero no se afirma.
12. **Portátil frente a sobremesa.** El 5675U es un portátil y el 4650G una torre; memoria, plataforma, BIOS y frecuencias difieren. No todas las diferencias se deben a la microarquitectura.
13. **Dos sesiones en el 4650G.** Muestran consistencia, pero no permiten estimar la variabilidad entre arranques con la misma potencia que las tres sesiones válidas del 5675U.
14. **Diferencia de la máscara entre microarquitecturas.** El mayor coste de la máscara en el 5675U que en el 4650G queda sin explicar con los datos disponibles; no se atribuye a una causa concreta.
15. **Alcance.** Spectre V1 en un proceso; nada de Meltdown, V2, cross-process o kernel.

---

## 12. Conclusiones

La ejecución especulativa permite que una comprobación de límites mal predicha deje un rastro en caché aunque el estado arquitectónico se restaure. En las dos máquinas estudiadas, `LFENCE` tiene un sobrecoste claramente mayor que el enmascarado de índices en todas las condiciones del barrido. La hipótesis principal se confirma, pero con matices: el enmascarado no es gratuito —+7,39 % y +22,43 % en el 5675U para W = 0 y W = 8 con 4 KiB— y su coste depende de la microarquitectura y de W; la diferencia entre Zen 2 y Zen 3 queda sin explicar. El sobrecoste de `LFENCE` no es monótono con el tamaño del array: con W = 0 el array grande lo aumenta y con W = 8/64 lo reduce en términos relativos porque la memoria domina el baseline. La comparación entre Zen 2 y Zen 3 muestra diferencias de latencia y de topología de L3 que refuerzan la necesidad de normalizar por TSC y de no comparar ciclos absolutos.

El trabajo no demuestra que una mitigación sea eficaz frente a un atacante real ni que una máquina sea segura. Esa ausencia de demostración no implica que el riesgo no exista: implica que el alcance y los datos disponibles no permiten afirmarlo.

---

## 13. Trabajo futuro

- Añadir una tercera microarquitectura, preferiblemente Intel, con el mismo protocolo y TSC medido.
- Aumentar el número de sesiones y de arranques para reducir la incertidumbre.
- Medir con *huge pages* para separar TLB y caché.
- Usar PMU o contadores de hardware para validar las latencias.
- Extender el modelo conceptual a otras variantes y a un atacante con ruido.
- Estudiar el efecto de distintas versiones de compilador y de opciones de optimización.

---

## 14. Bibliografía

La lista completa, con URL/DOI, estado de verificación y afirmaciones que respalda, está en [`docs/bibliografia.md`](../docs/bibliografia.md). Referencias principales:

[1] P. Kocher et al., “Spectre Attacks: Exploiting Speculative Execution”, IEEE S&P, 2019. DOI: 10.1109/SP.2019.00002.

[2] Y. Yarom y K. Falkner, “FLUSH+RELOAD: A High Resolution, Low Noise, L3 Cache Side-Channel Attack”, USENIX Security, 2014, pp. 719–732, ISBN 978-1-931971-15-7.

[3] Linux, `Documentation/admin-guide/hw-vuln/spectre.rst`.

[4] Linux, `Documentation/staging/speculation.rst` (`array_index_nospec`), verificado.

[5] AMD, “Software Techniques for Managing Speculation on AMD Processors”, rev. 1.24.18, febrero 2018, PID 90343-A; G-2 y V1-3, verificado.

[6] Intel, “Bounds Check Bypass / CVE-2017-5753 / INTEL-SA-00088”, verificado.

[7] AMD, *Software Optimization Guide for AMD Family 17h Models 30h and Greater*, pub. 56305, rev. 3.00, 2019; §2.6.2/§2.12 (L1d 4/5), §2.6.3 (L2 ≥12), §2.6.4 (L3 media 39, 4 núcleos/CCX), §2.7.2 (L2 DTLB 2048 entradas), verificado.

[8] AMD, *Software Optimization Guide for AMD EPYC 7003 Processors*, pub. 56665, rev. 3.00, 2020; §2.6.2 (L1d 4/5), §2.6.3 (L2 ≥12), §2.6.4 (L3 media 46, 8 núcleos/CCX), §2.7.2 (L2 DTLB 2048 entradas), verificado.

[9] P. Kocher, “Spectre Mitigations in Microsoft’s C/C++ Compiler”, 2018.

[10] P0928R1, “Mitigating Spectre v1 Attacks in C++”, 2020.

[11] Y. Zhu et al., “Place Protections at the Right Place: Targeted Hardening for Cryptographic Code against Spectre v1”, USENIX Security, 2025.

[12] Linux, “x86/cpu/AMD: Make LFENCE a serializing instruction”, T. Lendacky, 2018, commit `e4d0e84e490790798691aaa0f2e598637f1867ec`; bit 1 del MSR `0xC0011029` (DE_CFG).

---

## Anexo A. PoC hardware ilustrativa

La prueba de concepto en hardware del periodo de validación se conserva en [`docs/e2-anexo.md`](../docs/e2-anexo.md). No forma parte de los resultados principales y no se usa para afirmar eficacia. Se incluye solo como ilustración del mecanismo y de la diferencia entre estado arquitectónico y microarquitectónico.

## Anexo B. Reproducción

```bash
make
make smoke
make test
make figures
make validate
```

La estructura de datos y los comandos exactos están en [`docs/manual.md`](../docs/manual.md), [`docs/campaign.md`](../docs/campaign.md) y [`data/README.md`](../data/README.md).

## Anexo C. Ética y seguridad

Todo el trabajo se realizó en equipos propios, en un entorno controlado, sin atacar máquinas de terceros ni acceder a datos ajenos. No se desactivaron mitigaciones del sistema ni se usaron privilegios de kernel. El objetivo es académico: entender el mecanismo y medir el coste de las defensas.

---

## Lista de comprobación

- [x] Completar integrantes y datos de portada.
- [ ] Revisar cifras contra `data/derived/` y `report/`.
- [ ] Revisar citas y numeración de bibliografía.
- [ ] Revisar las marcas `[REVISAR]` y `[COMPLETAR]`.
- [ ] Añadir figuras definitivas con pie y ruta.
- [ ] Revisar estilo y extensión.
- [ ] Ensayar la defensa con la tabla E3 y la tabla Zen 2 vs Zen 3.
