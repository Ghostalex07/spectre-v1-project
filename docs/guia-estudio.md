# Guía de estudio — Spectre V1: ejecución especulativa, predicción de saltos y canales laterales en caché

**Para:** estudiantes de Arquitectura de Computadores que preparan la defensa de la memoria.
**Base:** `report/latex/memoria.tex` (fuente de verdad), `report/historico/memoria-borrador.md`, `docs/propuesta-y-validacion.md`, `docs/bibliografia.md`, `docs/limitations.md`, `docs/metrics.md`, `data/derived/` y `report/`.

## Cómo usar esta guía

Cada afirmación lleva una etiqueta de evidencia. No las mezcles al hablar:

| Etiqueta | Significado | Ejemplo |
|---|---|---|
| **[M]** | Medido en hardware (E1/E3, CSV en `data/`) | «L2 del 4650G: 10,27 ciclos TSC» |
| **[Mod]** | Resultado del modelo conceptual (`analysis/simulate_spectre.py`) | «el modelo recupera el byte en la variante base» |
| **[L]** | Literatura o documentación de fabricante | «AMD documenta 2048 entradas de L2 DTLB» |
| **[S]** | Supuesto de conversión o de método | «L1d = 4 ciclos de núcleo» |

**Regla de oro:** «el modelo recupera el secreto» no es «esta CPU filtra»; «0/N en esta máquina» no es «la mitigación es imposible de romper».

---

## 1. Mapa de la memoria

| § | Sección | Idea principal en una frase | Cifras clave |
|---|---|---|---|
| 1 | Introducción | La predicción de saltos y la especulación dejan rastro microarquitectónico aunque se restaure el estado arquitectónico; el trabajo mide caché y coste de mitigaciones. | 2 microarquitecturas AMD; 3 sesiones válidas + 1 excluida (5675U); 2 sesiones (4650G) |
| 2 | Adaptación de la propuesta | Tras la validación del profesor, la experimentación se reorienta a E1 y E3 y la explotación pasa a análisis documental y modelo. | E2 a anexo; E3 = 8 × 4 × 2 = 64 condiciones; 2 variantes por condición |
| 3 | Fundamentos | Pipeline, OoO, predictor, jerarquía de caché, estado arquitectónico/microarquitectónico y TSC. | L1d 192 KiB, L2 3 MiB, L3 16 vs 8 MiB; TSC 2295,68 / 3693,04 MHz |
| 4 | Spectre V1 (mecanismo) | Comprobación de límites mal predicha + acceso transitorio + canal Flush+Reload. | 256 líneas candidatas; factor ×512; MSR `0xC0011029` bit 1 |
| 5 | Modelo conceptual | Un predictor de 2 bits y una caché simulada reproducen la lógica: base filtra, LFENCE y máscara no. | 16 posiciones de `array1`; 1 byte recuperado (modelo) |
| 6 | Metodología | Dos máquinas nativas, protocolo por sesiones, barrido E3 y estadística por bloques. | 64 condiciones; 15 bloques × 3 repeticiones; TSC con 20 intervalos de 1 s |
| 7 | Resultados E1 | Calibración hit/miss, mesetas por nivel, resolución del TSC y conversión a ns y ciclos de núcleo. | umbral 138 / 222; L1d 3,49 / 2,13 ciclos TSC; paso 10,02 ns |
| 8 | Resultados E3 | LFENCE cuesta mucho más que la máscara en las 128 condiciones medidas (comparación condición a condición, incluidas las afectadas por la reutilización de índices), pero la máscara no es gratis y depende de W y del array. | +208,78 % vs +7,39 %; +553,09 % vs +1,55 %; 96/128 no afectadas: +10,78 a +648,45 %; IC disjuntos 125/128 |
| 9 | Discusión | L3 por CCX frente a L3 unificada; LFENCE frente a máscara; el compilador; qué se puede concluir. | L3 doc. 39 / 46 ciclos; medido 40,79 / 52,91 (rango propio); 1–3 MiB: 40,79 / 48,66; +4,6 % / +5,8 %; +8,7 % de 1–3 a 4–6 MiB en el 5675U |
| 10 | Respuesta al profesor | Se responden los seis puntos de la validación, incluido «Mitigation» y los resultados negativos. | 6 puntos; 0/N como cota; 1 sesión excluida |
| 11 | Limitaciones | Quince limitaciones declaradas: cobertura, TSC, gobernador, TLB, eficacia, supuestos. | 15 puntos; 2 sesiones en la torre; L1d = 4 supuesto |
| 12 | Conclusiones | Hipótesis principal confirmada con matices; no se demuestra eficacia. | +7,39 % y +22,43 % de máscara en el 5675U; LFENCE no monótono; W = 4–16 mantiene la diferencia en ns y se estrecha con W = 32 |
| 13 | Trabajo futuro | Tercera microarquitectura, más sesiones, huge pages, PMU, más compiladores. | 3.ª µarch (ideal Intel); `madvise(MADV_HUGEPAGE)`; PMU |
| A–C | Anexos | PoC ilustrativa, reproducción y ética. | 5 comandos `make`; sin `sudo`; sin desactivar mitigaciones |

**Recorrido de estudio recomendado:** §3 → §4 → §7 → §8 → §9 → §11. Las secciones 1, 2 y 10 son de encuadre; los anexos solo se defienden si se preguntan.

---

## 2. Glosario por temas

### 2.1 Pipeline, especulación y predicción

| Término | Definición sencilla | Por qué importa | Sección |
|---|---|---|---|
| **Pipeline** | División de la ejecución en etapas para solapar instrucciones. | Explica por qué hay instrucciones «en vuelo» que aún no son definitivas. | §3.1 |
| **Ejecución fuera de orden (OoO)** | El núcleo ejecuta instrucciones en otro orden si no hay dependencias. | Crea la ventana en la que cabe trabajo especulativo; sin OoO no hay fuga. | §3.1 |
| **Predicción de saltos** | El procesador apuesta por un camino antes de resolver la condición. | Es el disparador de Spectre V1: se entrena para que apueste «tomado». | §3.1, §4.1 |
| **Predictor de saltos** | Estructura microarquitectónica que aprende patrones de saltos. | Su estado sobrevive al *squash* y es lo que el atacante entrena. | §3.1 |
| **Ejecución transitoria** | Instrucciones ejecutadas especulativamente que nunca se retiran. | Es donde ocurre el acceso fuera de rango. | §1, §4.1 |
| **Ventana transitoria** | Intervalo entre la emisión especulativa y la detección del fallo. | Su tamaño decide cuánto trabajo «sucio» cabe. | §4.1 |
| **Squash / retiro (*commit*)** | Al fallar la predicción se descarta el camino; solo lo retirado es arquitectónico. | El *squash* restaura registros y memoria, no la caché. | §4.1 |
| **Estado arquitectónico** | Registros, memoria, flags, PC: lo que el programa puede observar. | Es lo que el *squash* restaura correctamente. | §3.3 |
| **Estado microarquitectónico** | Cachés, predictores, búferes, TLB. | Es lo que sobrevive y permite el canal lateral. | §3.3 |
| **SMT** | Dos hilos comparten un núcleo físico (6 núcleos / 12 hilos aquí). | El hermano SMT introduce ruido; se documenta pero no siempre se aísla. | §11 (limitación 4) |

### 2.2 Caché, topología y TLB

| Término | Definición sencilla | Por qué importa | Sección |
|---|---|---|---|
| **Línea de caché** | Unidad de transferencia; 64 B en x86-64 y en el *pointer chasing*. | El canal lateral distingue líneas, no bytes. | §4.1, §6.2 |
| **L1d** | Caché de datos de primer nivel: 32 KiB por núcleo aquí. | Es la meseta que fija la escala de la conversión. | §3.2, §7.2 |
| **L2** | Segundo nivel: 512 KiB por núcleo. | Su latencia se compara con el mínimo documentado de 12 ciclos. | §3.2, §7.2 |
| **L3** | Último nivel, compartido: 16 MiB (Zen 3) o 2 × 4 MiB (Zen 2). | La L3 «útil» por núcleo no es la suma de instancias. | §3.2, §9.1 |
| **CCX** (*Core Complex*) | Grupo de núcleos que comparte una L3. | En Zen 2 son 4 núcleos/4 MiB; en Zen 3, 8 núcleos/16 MiB. Explica el escalón de la curva. | §3.2, §9.1 |
| **CCD** | Dominio de chiplets que agrupa CCX. | Contexto estándar; **la memoria no usa el término**: en estas APU monolíticas lo relevante es el CCX. | — (contexto) |
| **TLB / DTLB** | Caché de traducciones de página; la DTLB traduce datos. | Un *working set* que cabe en caché pero no en TLB paga *page walks*. | §7.2, §11 (limitación 5) |
| **Página de 4 KiB** | Tamaño de página base de x86-64. | 2048 entradas × 4 KiB = 8 MiB de cobertura: justifica el límite de 6 MiB. | §7.2, §11 |
| **Pointer chasing** | Recorrer cargas dependientes (`p = *p`) para medir latencia. | Elimina paralelismo y promedia millones de cargas: resuelve lo que un acceso único no. | §6.2, §7.3 |
| **Permutación de Sattolo** | Permutación con un único ciclo. | Garantiza recorrer todo el *working set* una vez, sin repeticiones. | §6.2 |
| **Prefetcher** | Precargador hardware que detecta patrones de acceso. | La permutación aleatoria evita que acierte y falsee la latencia medida. | §6.2 (`docs/metrics.md`) |
| **Paralelismo a nivel de memoria (MLP)** | Varios fallos de caché en vuelo a la vez. | Explica por qué LFENCE castiga más con array grande en W = 0 (interpretación, no medida). | §8, §9.2 |
| **Huge pages** | Páginas de 2 MiB o 1 GiB que reducen la presión de TLB. | Se piden con `madvise(MADV_HUGEPAGE)`, no se fuerzan; quedan como trabajo futuro. | §11, §13 |

### 2.3 Spectre V1 y canales laterales

| Término | Definición sencilla | Por qué importa | Sección |
|---|---|---|---|
| **Spectre V1** | Ataque que explota una comprobación de límites mal predicha. | Es el objeto del trabajo. | §4 |
| **Canal lateral** | Inferencia de información por efectos observables (tiempo, caché). | Convierte el rastro microarquitectónico en dato legible. | §4.1 |
| **`array1` / `array2`** | Vector de bytes válidos / vector grande usado como canal. | `array1[x]` da el byte; `array2` lo convierte en línea distinguible. | §4.1 |
| **Factor ×512** | Separación entre candidatos en `array2`. | Cada valor de byte cae en una línea distinta: 256 candidatos. | §4.1 |
| **Flush+Reload** | Expulsar una línea, ejecutar la víctima y medir la recarga. | La línea más rápida es la que tocó la víctima. | §4.1 |
| **`clflush`** | Invalida una línea de caché. | Expulsa el rastro previo antes de medir. | §4.1 |
| **`rdtscp` / `rdtsc`** | Leen el contador de tiempos; `rdtscp` espera a las instrucciones previas. | Instrumento de medida de todo el trabajo. | §3.4, §6.2 |
| **TSC** (*Time Stamp Counter*) | Contador que avanza a una frecuencia de referencia fija. | Sus ciclos no son comparables entre máquinas sin normalizar. | §3.4 |
| **Frecuencia de referencia vs. de núcleo** | El TSC va a su frecuencia; el núcleo varía con turbo y gobernador. | Un ciclo TSC no es un ciclo de núcleo; la conversión necesita un supuesto. | §3.4, §7.2 |
| **Umbral** | Valor en ciclos que separa *hit* de *miss*. | Es por máquina; copiarlo invalida la comparación. | §6.2, §7.1 |

### 2.4 Mitigaciones

| Término | Definición sencilla | Por qué importa | Sección |
|---|---|---|---|
| **LFENCE** | Barrera de carga que, si es serializante, impide ejecutar las cargas posteriores. | Corta la fuga porque la carga vulnerable no llega a emitirse. | §4.2 |
| **Serialización de dispatch** | No se despachan instrucciones posteriores hasta completar la barrera. | Es la causa del coste alto: se vacía el solapamiento. | §4.2 |
| **MSR** (*Model Specific Register*) | Registro de configuración del procesador. | El bit 1 del MSR `0xC0011029` hace serializante a LFENCE en AMD. | §4.2 |
| **`array_index_nospec`** | Macro del kernel que acota el índice a `[0, size)` durante la especulación. | Es la referencia de la máscara correcta en x86. | §4.2 |
| **`cmov`** | Movimiento condicional sin salto. | Si el compilador convierte el `if` en `cmov`, desaparece el salto que el ataque necesita. | §4.2 |
| **If-conversion** | Transformación de un salto en ejecución condicional. | Se desactiva en el *baseline* con `-fno-if-conversion -fno-if-conversion2`. | §4.2 |
| **`cmp` + `sbb` + `and`** | Secuencia que calcula la máscara a partir de la comparación. | Es la implementación que el compilador no puede eliminar. | §4.2 |
| **Gobernador `powersave`** | Política de frecuencia que prioriza consumo. | El 4650G lo usó; las lecturas en reposo no representan la frecuencia de medida. | §11 (limitación 3) |

### 2.5 Medida del tiempo y estadística

| Término | Definición sencilla | Por qué importa | Sección |
|---|---|---|---|
| **Mediana** | Valor central; robusta a colas largas. | Es la métrica principal: las latencias no son normales. | §6.4 |
| **Percentiles p5 / p95** | Valores que dejan el 5 % a cada lado. | Describen dispersión de las muestras individuales. | §6.4 |
| **IQR** | Rango intercuartílico (p75 − p25). | Resume la dispersión sin colas; se reporta junto a p5–p95. | §6.4 (`docs/metrics.md`) |
| **IC95** | Intervalo con 95 % de confianza para el estimador. | Distingue una diferencia real de una compatible con ruido. | §6.4 |
| **Bootstrap** | Remuestreo con reemplazo para estimar la incertidumbre. | No requiere supuestos de normalidad. | §6.4 |
| **Bootstrap por bloques emparejados** | Remuestrea bloques completos y compara el mismo bloque entre variantes. | Evita tratar repeticiones del mismo bloque como independientes. | §6.3, §8 |
| **Wilson** | IC para proporciones (E2). | Se usa si hay PoC; no hay resultados E2 en la campaña principal. | `docs/metrics.md` |

---

## 3. Explicaciones paso a paso

### 3.1 Spectre V1: del entrenamiento al byte recuperado

```text
[1] Entrenamiento (muchas veces)
    victim(i) con i < array1_size  ->  el predictor aprende "salto tomado"

[2] Preparación
    clflush(array1_size)   expulsa el limite de cache (y retrasa la comprobacion)
    clflush(array2)        expulsa el rastro de la ejecucion anterior

[3] Disparo
    victim(x) con x fuera de rango
        prediccion: TOMADO  -> se especula el cuerpo
        cuerpo:    temp &= array2[ array1[x] * 512 ]
        array1[x] trae el byte secreto S
        array2[S*512] carga UNA linea de array2 en cache

[4] Squash
    la comprobacion real resulta FALSA -> se descartan registros y memoria
    la linea de array2[S*512] SIGUE en cache  (estado microarquitectonico)

[5] Recuperacion (Flush+Reload)
    para c = 0..255:  t[c] = tiempo de recargar array2[c*512]
    argmin t[c] = S
```

Por qué funciona: la restauración es arquitectónica, no microarquitectónica. Lo único que se conserva es la huella en caché, y el tiempo de recarga la revela. [L] Kocher et al.; [§4.1].

### 3.2 Por qué LFENCE lo impide y por qué la máscara también

```text
BASELINE        cmp  x, limit
                jb   cuerpo          <- el predictor puede equivocarse aqui
                ...
        cuerpo: mov  al, [array1 + x]      <- carga vulnerable

LFENCE          cmp  x, limit
                jb   cuerpo
                ...
        cuerpo: lfence                     <- no se emite nada posterior
                mov  al, [array1 + x]      <- hasta resolver el salto

MASK            cmp  x, limit
                jb   cuerpo
                ...
        cuerpo: cmp  x, limit
                sbb  rmask, rmask          <- 0 si fuera de rango, -1 si dentro
                and  x, rmask              <- x queda acotado
                mov  al, [array1 + x]      <- si se especula, lee array1[0]
```

- **LFENCE:** si es serializante, la carga no se emite hasta que el salto se resuelve; en el camino especulativo no hay acceso fuera de rango. [L] AMD G-2 / Intel.
- **Máscara:** el índice pasa a depender de la comparación; incluso especulando, el acceso cae en `array1[0]`, que es válido y no depende del secreto. [L] V1-3 / `array_index_nospec`.

**Por qué la máscara es más barata:** LFENCE vacía el solapamiento de todo lo que viene detrás (serializa el *dispatch*); la máscara solo añade dos operaciones y una dependencia de datos sobre el índice. La memoria lo confirma en magnitud: +208,78 % frente a +7,39 % en la misma condición [M], pero el mecanismo se argumenta desde la documentación.

### 3.3 Por qué el compilador eliminaba la máscara y cómo se resolvió

```text
mal:   if (x < limit) { idx = x & mask;   y = array[idx]; }
       El compilador sabe que dentro de la rama x < limit
       => x & mask == x  => elimina el AND
       => el binario NO contiene la mitigacion

bien:  if (x < limit) {
           asm("cmp %2,%1; sbb %0,%0; and %0,%1" : ...);   // opaco al optimizador
           y = array[idx];
       }
       El compilador ya no puede razonar sobre el rango del indice
       => se conserva cmp + sbb + and
```

Lección: una mitigación en el código fuente no garantiza una mitigación en el binario. Por eso el método incluye `objdump` y `tests/test_e3_asm.py`. La comprobación del ensamblador exige: `load_baseline` con salto y sin `cmov`; `load_lfence` con `lfence`; `load_mask` con salto, `cmp`/`sbb`/`and`, sin `lfence` ni `cmov`. [§4.2, §9.3]

### 3.4 Pointer chasing, Sattolo y prefetcher

```text
Buffer de N nodos de 64 B, cada uno con el puntero al siguiente:

  nodo0 -> nodo7 -> nodo2 -> ... -> nodo0        (un unico ciclo)

  p = head
  for (h = 0; h < hops; h++) p = *(void**)p;      // cada carga depende de la anterior
  cycles_per_load = total_cycles / hops
```

- **Dependencia total:** no hay cargas independientes que solapar; se mide latencia, no ancho de banda.
- **Sattolo:** produce una permutación de ciclo único; se recorre todo el *working set* exactamente una vez. Fisher-Yates daría varios ciclos y no se podría recorrer entero.
- **Prefetcher:** un recorrido con paso fijo o secuencial sería detectado y precargado; la permutación aleatoria lo impide.
- **Promediado:** millones de cargas hacen que el resultado tenga resolución de fracción de ciclo, aunque cada medida individual esté cuantizada. [§6.2, §7.3]

### 3.5 TSC entre máquinas: a ns y a ciclos de núcleo

```text
Paso 1. ciclos TSC -> ns
        t_ns = ciclos_TSC * 1000 / f_TSC_MHz

        4650G: 10,27 * 1000 / 3693,04 = 2,78 ns   (L2)
        5675U:  6,72 * 1000 / 2295,68 = 2,93 ns   (L2)

Paso 2. frecuencia de nucleo implicita (SUPUESTO L1d = 4 ciclos)
        f_core = 4 / t_ns(L1d)
        4650G: 4 / 0,95 = 4,23 GHz
        5675U: 4 / 0,93 = 4,32 GHz

Paso 3. ns -> ciclos de nucleo
        ciclos_core = t_ns * f_core
        4650G: 2,78 * 4,23 = 11,77
        5675U: 2,93 * 4,32 = 12,63
```

Conclusión didáctica: **la L2 del 5675U parece «más rápida» en ciclos TSC (6,72 frente a 10,27) y es prácticamente igual en ns (2,93 frente a 2,78)**. Comparar ciclos TSC sin convertir es el error clásico. [§3.4, §7.2]

### 3.6 Granularidad de ~10 ns y por qué hace falta pointer chasing

```text
paso TSC = 23 tics (5675U) = 37 tics (4650G) = 10,02 ns en ambas

mediana de hit: 46 tics = 2 pasos = 20,04 ns
                74 tics = 2 pasos = 20,04 ns
```

Un acceso aislado con `rdtscp` solo puede devolver múltiplos de ~10 ns; la latencia real de L1d (~0,93 ns) es diez veces menor y queda aplastada por la cuantización. Por eso E1 calibración **solo separa *hit* de *miss*** (umbral en el valle) y la latencia por nivel se obtiene con *pointer chasing*, que promedia millones de cargas. [§7.1, §7.3]

### 3.7 El escalón de L3: 4 MiB en Zen 2, 8–16 MiB en Zen 3

```text
4650G (2 CCX x 4 MiB)                5675U (1 CCX x 16 MiB)
  1 MiB  31,7 ciclos                   1 MiB  23,3
  2 MiB  36,5                          4 MiB  27,7
  3 MiB  47,0                          6 MiB  29,0
  4 MiB  91,5   <- salto (fin de CCX)  8 MiB  32,8
  6 MiB 315,1   <- memoria            12 MiB  93,3   <- salto
 16 MiB 422,8                         16 MiB 158,3   <- memoria
```

- **Zen 2:** el núcleo solo ve rápida la L3 de **su** CCX. Los 8 MiB totales no son 8 MiB útiles para un hilo. [M]
- **Zen 3:** la L3 es unificada de 16 MiB, pero el escalón aparece **entre 8 y 12 MiB**, antes de 16. Es **compatible** con el alcance del L2 DTLB (2048 entradas × 4 KiB = 8 MiB) [L], pero el salto de ~33 a ~93 ciclos es grande: probablemente se suman otros efectos cerca de la capacidad de la L3 (reemplazo, ocupación por otros datos). Sin *huge pages* no se pueden separar. [M] + [L]
- No se puede separar TLB de caché sin *huge pages*; por eso el límite de la ventana de L3 es 6 MiB y la diferencia 30,26 → 28,15 ciclos se interpreta como TLB residual, no como certeza. [§7.2, §11]

### 3.8 LFENCE con array grande en W = 0 y con W grande

```text
W = 0, 4 KiB     iteracion: cargar (hit L1) + comparar + sumar
                 baseline barato -> LFENCE serializa un bucle ya corto
                 5675U +208,78 %   4650G +177,29 %

W = 0, 64 MiB    baseline: fallos de cache, pero iteraciones independientes
                 -> varios fallos en vuelo (MLP)
                 LFENCE: un fallo detras de otro
                 5675U +424,56 %   4650G +553,09 %

W = 64, 64 MiB   baseline: 64 operaciones dependientes por iteracion
                 el coste fijo de serializar se diluye
                 5675U +13,80 %    4650G +22,34 %
```

La lectura es **coherente con** la documentación de LFENCE, pero la memoria advierte: no es una medida directa de la causa. Lo medido es el sobrecoste; el mecanismo es interpretación. [§8, §9.2]

### 3.9 Sobrecoste e IC bootstrap por bloques

```text
1. block_statistics(_with_session_block(rows)):
      clave[b] = "sesion:block_id"
      x[b,v] = mediana(cycles_per_iter de las 3 repeticiones del bloque b)

2. common = interseccion(claves de baseline, claves de la variante v)
   overhead_pct = 100 * (mediana_{b in common}(x[b,v])
                         - mediana_{b in common}(x[b,base]))
                        / mediana_{b in common}(x[b,base])

3. paired_block_bootstrap:
      B = 2000 remuestreos (e3_conditions.condition_table)
      para r = 1..B:
          sample = B IDs de common, con reemplazo
          base_r = mediana_{b in sample}(x[b,base])
          var_r  = mediana_{b in sample}(x[b,v])
          pct_r  = 100 * (var_r - base_r) / base_r
      IC95 = percentiles 2,5 y 97,5 de los pct_r
             (indices int(0.025*B) e int(0.975*B)-1)
      si common esta vacio: NaN
```

La implementación exacta está en `analysis/common.py` (`block_statistics` y `paired_block_bootstrap`), `analysis/plot_e3_sweep.py` (`_summarize_combo`, que prefija `sesión:block_id`) y `analysis/e3_conditions.py` (`condition_table`, que pasa `n_boot=2000`). No se promedia por sesión: se toman las medianas de los bloques y luego la mediana de esos valores; el IC remuestrea bloques completos emparejados. Por qué así: las repeticiones de un mismo bloque comparten temperatura, frecuencia y estado del predictor; tratarlas como independientes estrecharía el IC artificialmente. Y el emparejamiento es posible porque las tres variantes usan **los mismos índices** y se intercalan por bloques en orden aleatorio. [§6.3, §8]

**Por qué `B = 2000` y no 10.000:** `analysis/e3_conditions.py::condition_table` usa `n_boot=2000` con semilla `12345`; el resto de análisis usa 10.000. Con 2.000 remuestreos los percentiles 2,5 y 97,5 son estables a la precisión reportada (décimas de punto porcentual), y 10.000 no cambiaría las conclusiones: multiplicaría por cinco el coste sobre 64 condiciones. La semilla fija hace la tabla reproducible.

### 3.10 Validez por meseta de L1d, no por frecuencia registrada

```text
criterio: |L1d_sesion - mediana(L1d_maquina)| / mediana <= 3 %
          + scripts sin errores
          + se agrega solo con >= 3 sesiones validas

5675U  20261124-200944   3,605   +67,74 %   EXCLUIDA
       20261125-084943   2,159    +0,48 %   valida
       20261125-141147   2,139    +0,48 %   valida
       20261125-143804   2,126    +1,05 %   valida

4650G  20261201-180834   3,491    +0,02 %   valida
       20261201-183440   3,493    +0,02 %   valida
```

La meseta de L1d es una latencia fija en ciclos de núcleo; medida en ciclos TSC escala con la relación núcleo/TSC, así que sirve como indicador de la frecuencia **bajo carga**. Los `freq_*.log` se toman en reposo entre bloques y con `powersave` cambian hasta un 45 % (4259 → 2382 MHz): no son criterio. Con el criterio antiguo, las dos sesiones del 4650G habrían quedado inválidas; con L1d quedan al 0,02 %. Ese cambio de veredicto se documenta. [§6.1, §11]

---

## 4. Cifras que hay que saberse

### 4.1 Latencias por nivel (E1 jerárquico, sesión canónica)

| Nivel | 4650G (Zen 2) | 5675U (Zen 3) | Qué significa |
|---|---:|---:|---|
| L1d | 3,49 TSC / 0,95 ns / 4,00 núcleo | 2,13 / 0,93 / 4,00 | Fila de escala: 4 ciclos es **[S]**, no resultado |
| L2 | 10,27 / 2,78 / 11,77 | 6,72 / 2,93 / 12,63 | Cerca del mínimo documentado de 12 ciclos [L] |
| L3 (rango propio) | 35,60 / 9,64 / 40,79 | 28,15 / 12,26 / 52,91 | Ventana 1–3 MiB (Zen 2) y 4–6 MiB (Zen 3) |
| L3 (1–3 MiB) | 35,60 / 9,64 / 40,79 | 25,89 / 11,28 / 48,66 | Mismo rango en ambas: comparación principal (+17,0 %) |
| Memoria | 463,03 / 125,38 / 530,49 | 274,75 / 119,68 / 516,47 | Incluye TLB y *page walks*, no DRAM pura |

Lectura: en **ns** las dos memorias son casi iguales (~120–125 ns) y la L2 también (~2,8–2,9 ns); la diferencia grande está en L3. La comparación principal usa el mismo rango de 1–3 MiB en ambas máquinas: 9,64 frente a 11,28 ns, un 17,0 % más en Zen 3. La comparación con el rango propio de cada máquina (1–3 frente a 4–6 MiB) da 9,64 frente a 12,26 ns, un 27 % más, pero mezcla tamaños distintos, así que es secundaria; en el 5675U pasar de 1–3 a 4–6 MiB sube de 48,66 a 52,91 ciclos (+8,7 %), un efecto que depende del tamaño y es compatible con la explicación del ≈5 % residual (TLB), sin demostrarla. La meseta de 1–3 MiB se calcula con el mismo método en ambas máquinas (mediana de las muestras crudas de la ventana, P23), así que los dos valores son comparables.

### 4.2 L3: documentada frente a medida

| Microarquitectura | Documentada [L] | Medida rango propio [M] | Diferencia | Medida 1–3 MiB [M] | Diferencia | Interpretación |
|---|---:|---:|---:|---:|---:|---|
| Zen 2 (4650G) | 39 ciclos | 40,79 | +4,6 % | 40,79 | +4,6 % | Casi coincide en ambos rangos: el supuesto L1d = 4 no desvía mucho |
| Zen 3 (5675U) | 46 ciclos | 52,91 | +15,0 % | 48,66 | +5,8 % | Con el mismo rango, ambas quedan entre +4,6 y +5,8 %; el +15 % se debe sobre todo a comparar rangos distintos |

### 4.3 Sobrecostes E3 (selección, `inrange`, IC95 entre corchetes)

| W | Array | Máquina | LFENCE | Máscara |
|---:|---:|---|---:|---:|
| 0 | 4 KiB | 5675U | +208,78 [207,02; 211,71] | +7,39 [7,04; 9,11] |
| 0 | 4 KiB | 4650G | +177,29 [172,66; 178,84] | +0,07 [−1,61; 2,01] |
| 0 | 64 MiB | 5675U | +424,56 [350,04; 438,21] | +3,09 [−0,18; 8,73] |
| 0 | 64 MiB | 4650G | +553,09 [551,21; 553,87] | +1,55 [0,92; 1,92] |
| 8 | 4 KiB | 5675U | +199,56 [198,35; 200,47] | +22,43 [22,16; 22,79] |
| 8 | 4 KiB | 4650G | +228,08 [226,86; 228,85] | +10,03 [9,70; 11,75] |
| 8 | 64 MiB | 5675U | +145,70 [130,97; 162,98] | +12,48 [5,96; 20,14] |
| 8 | 64 MiB | 4650G | +169,54 [169,01; 170,03] | +4,66 [4,42; 4,93] |
| 64 | 4 KiB | 5675U | +45,94 [45,71; 46,21] | +2,14 [2,02; 2,24] |
| 64 | 4 KiB | 4650G | +34,46 [34,35; 34,53] | +1,99 [1,93; 2,05] |
| 64 | 64 MiB | 5675U | +13,80 [11,74; 16,38] | +0,97 [−1,22; 2,91] |
| 64 | 64 MiB | 4650G | +22,34 [22,10; 22,73] | +0,96 [0,81; 1,20] |

Tres ideas que resumen la tabla: LFENCE es mucho más caro —en la selección va de +13,80 % a +553,09 %, mientras que la máscara va de +0,07 % a +22,43 %; en W = 0 la diferencia es de decenas a cientos de veces el sobrecoste de la máscara, según la condición—; la máscara **no** es gratis en Zen 3 (+22,43 % en W = 8 con 4 KiB); y el orden entre máquinas cambia con W, array y variante. La comparación es condición a condición: en las 128 condiciones medidas los IC95 de LFENCE y de la máscara son disjuntos en 125 de 128; las tres con solape son del 5675U con 64 MiB y W = 64 (`random_p1`, `random_p10`, `random_p50`), es decir, afectadas por la reutilización de índices. En tiempo absoluto (inrange, 4 KiB), la diferencia Zen 2/Zen 3 se mantiene con W = 4–32 (W = 8: 0,90 frente a 0,39 ns; W = 16: 1,01 frente a 0,42 ns), con W = 0–2 ambas añaden décimas de ns o menos (dentro del ruido) y con W = 64 son similares (0,94 frente a 0,97 ns).

### 4.4 Frecuencias, TSC y resolución

| Dato | 4650G | 5675U | Qué significa |
|---|---:|---:|---|
| Frecuencia TSC [M] | 3693,04 MHz | 2295,68 MHz | Frecuencia de referencia, no de núcleo |
| Paso mínimo del TSC [M] | 37 tics | 23 tics | Ambos = 10,02 ns |
| Mediana de *hit* [M] | 74 tics (20,04 ns) | 46 tics (20,04 ns) | Dos pasos: cuantizada |
| Mediana de *miss* [M] | 481 tics | 276 tics | Tras `clflush` la línea se lee de memoria; incluye coste del temporizador y cuantización del TSC; coherente con ~120–125 ns de E1 jerárquico |
| Frecuencia de núcleo implícita [S] | 4,23 GHz | 4,32 GHz | Derivada de L1d = 4 ciclos |

### 4.5 Otras cifras de contexto

| Dato | Valor | Fuente |
|---|---|---|
| Condiciones E3 | 8 W × 4 predictibilidades × 2 arrays = 64 | §6.3 |
| Diseño por condición | 15 bloques × 3 repeticiones; variantes intercaladas | §6.3 |
| Muestras E1 calibración | 10.000 por modo | `docs/metrics.md` |
| Muestras del temporizador | 300.000; se publica aparte y **no se resta** | `data/derived/tsc_resolution.csv` |
| Estimación TSC | 20 intervalos de 1 s con `CLOCK_MONOTONIC_RAW` | §6.2 |
| DTLB L2 (4 KiB) | 2048 entradas → 8 MiB | [L] guías 17h y 19h |
| Repeticiones: 3 vs 30 | E3 antiguo (mask sin comprobación de límites): +10,7 % con 3 reps frente a +1,3 % con 30; solo lección metodológica | `docs/metrics.md` |

---

## 5. Preguntas probables del profesor

### A. Fundamentos y mecanismo

**P1. ¿Por qué un fallo de predicción no basta para filtrar?**
Porque el *squash* restaura registros y memoria, pero no la caché. El dato no se «lee»: se infiere del tiempo de recarga de una línea que la ejecución transitoria dejó cargada. Sin canal lateral, el valor transitorio es inobservable. §3.3, §4.1.

**P2. Diferencia entre estado arquitectónico y microarquitectónico.**
Arquitectónico = registros, memoria, flags, PC: lo que el programa ve. Microarquitectónico = cachés, predictores, TLB, búferes. Spectre V1 existe en la grieta entre ambos: el primero se restaura, el segundo no. §3.3.

**P3. ¿Por qué se entrena el predictor con índices válidos?**
Para que aprenda «salto tomado». Cuando llega el índice fuera de rango, el procesador apuesta por el mismo camino y ejecuta el cuerpo antes de comprobar. Sin entrenamiento, la predicción sería «no tomado» y no habría ventana. §4.1.

**P4. ¿Por qué `array2[array1[x] * 512]`?**
El factor 512 (ocho líneas de 64 B) hace que cada valor posible del byte caiga en una línea distinta. Así el canal distingue 256 candidatos midiendo 256 líneas. §4.1.

**P5. ¿Por qué se hace `clflush` de `array1_size` y de `array2`?**
La memoria lo presenta como expulsión del rastro previo, para que la medida no herede estado. Además, si el límite no está en caché, la comprobación tarda más en resolverse y la ventana transitoria se agranda; eso último es del artículo original [L], no una medida de este trabajo. §4.1.

**P6. ¿Por qué no basta con leer `array2` después?**
Porque el acceso fue transitorio: arquitectónicamente no ocurrió. El único rastro es que la línea quedó en caché; hay que medir tiempos para saber cuál. §4.1.

**P7. ¿Qué aporta la ejecución fuera de orden?**
Permite tener instrucciones en vuelo más allá del salto no resuelto. Sin OoO, el procesador se pararía en la comprobación y no habría acceso transitorio. §3.1.

**P8. ¿Por qué la caché y no otro canal?**
Porque es un canal temporal de alta resolución y bajo ruido, y porque el propio trabajo mide la jerarquía. Otros canales quedan fuera de alcance. [L] Yarom y Falkner; §4.1.

### B. Mitigaciones

**P9. ¿Cómo impide LFENCE la fuga?**
Si es serializante, no se despachan instrucciones posteriores hasta resolver el salto; la carga vulnerable nunca se emite en el camino especulativo. En AMD hace falta el bit 1 del MSR `0xC0011029`; en Intel es serializante por diseño. En el 5675U (Zen 3) el hardware lo anuncia (CPUID Fn8000_0021_EAX[2] = 1, EAX = `0x0000004d`); en el 4650G (Zen 2) no existe la hoja `0x80000021` (máximo `0x80000020`), así que depende de DE_CFG[1], que Linux activa, pero no se ha verificado leyendo el MSR porque requiere root. §3.2, §8.1.

**P10. ¿Cómo lo impide la máscara?**
El índice se calcula con una máscara dependiente de la condición. Fuera de rango, la máscara es 0 y el acceso cae en `array1[0]`: válido y sin relación con el secreto. La dependencia de datos impide que el procesador «adivine» el índice. §4.2.

**P11. ¿Por qué la máscara es más barata?**
Porque no serializa: añade dos operaciones y una dependencia sobre el índice, pero deja que el resto siga solapándose. LFENCE corta todo lo posterior. La magnitud se mide (+208,78 % frente a +7,39 %); el mecanismo se argumenta desde la documentación. §9.2.

**P12. ¿Por qué el compilador eliminaba la máscara?**
Porque dentro de `if (x < limit)` deduce `x < limit` y concluye `x & mask == x`. La solución fue escribirla en ensamblador en línea (`cmp` + `sbb` + `and`), como `array_index_nospec` en x86, y verificar con `objdump`. §4.2, §9.3.

**P13. ¿Qué relación tiene eso con `-fno-if-conversion`?**
Ninguna directa: esas opciones se aplican al *baseline* para que conserve un salto real en lugar de un `cmov`. El problema de la máscara era otro: eliminación del `and` por razonamiento de rangos. §4.2.

**P14. ¿La máscara es gratis?**
No. En el 5675U cuesta +7,39 % en W = 0 y +22,43 % en W = 8 con 4 KiB; en el 4650G, +0,07 % y +10,03 %. Su IC cruza cero en algunas condiciones, pero no en todas. §9.2, §12.

### C. E1, TSC y topología

**P15. ¿Por qué medir con TSC y no con ciclos de núcleo?**
Porque sin privilegios no se puede fijar la frecuencia ni desactivar el turbo. El TSC da ciclos de referencia estables; se convierte a ns con su frecuencia medida y a ciclos de núcleo con un supuesto. §3.4, §11.

**P16. ¿Cómo se pasa de ciclos TSC a ns y a ciclos de núcleo?**
`ns = ciclos × 1000 / MHz_TSC`. Después `f_core = 4 / ns(L1d)` y `ciclos_core = ns × f_core`. Ejemplo: L2 del 5675U = 6,72 × 1000 / 2295,68 = 2,93 ns; × 4,32 = 12,63 ciclos. §3.4, §7.2.

**P17. ¿Qué fiabilidad tiene L1d = 4 ciclos?**
Es un supuesto, no un resultado: las guías de AMD dan 4 ciclos para enteros con direccionamiento simple (5 para complejo en Zen 2). La fila L1d solo fija la escala, y todas las cifras de ciclos de núcleo heredan su incertidumbre. §7.2, §11.

**P18. Si la resolución es de 10 ns, ¿cómo se mide L1d?**
No con un acceso único. *Pointer chasing* promedia millones de cargas dependientes; `cycles_per_load = total_cycles / hops` tiene resolución de fracción de ciclo. La calibración solo separa *hit* de *miss*. §7.3.

**P19. ¿Por qué Sattolo y no Fisher-Yates?**
Sattolo genera una permutación de ciclo único: se recorre todo el *working set* exactamente una vez. Fisher-Yates produce varios ciclos y no se podría recorrer entero sin repeticiones. §6.2.

**P20. ¿Por qué el escalón de Zen 2 está en 4 MiB?**
Porque su L3 está partida en dos CCX de 4 MiB; un núcleo solo ve rápida la de su CCX. La curva salta de 47,0 ciclos TSC en 3 MiB a 91,5 en 4 MiB y 315,1 en 6 MiB. §9.1.

**P21. ¿Por qué el de Zen 3 aparece entre 8 y 12 MiB y no en 16?**
El escalón es compatible con el alcance del L2 DTLB (8 MiB = 2048 × 4 KiB) [L], pero el salto de ~33 a ~93 ciclos TSC es grande y probablemente se suman otros efectos cerca de la capacidad de la L3 (reemplazo, ocupación por otros datos). Sin *huge pages* no se pueden separar. Con 12 MiB ya hay 93,3 ciclos y con 16, 158,3. §7.2, §9.1, §11.

**P22. ¿Cuál es la L3 «real» del 4650G: 8 MiB o 4 MiB?**
Físicamente 8 MiB (2 × 4), pero para un hilo la útil es 4 MiB. Por eso la comparación se hace por CCX y no por el total. §9.1.

**P23. ¿Cómo se calcula la meseta de L3?**
Con un único método, `plot_e1_hierarchy.py::summarize_plateau`: toma las 120 muestras crudas de los tamaños de la ventana y calcula su mediana con IC bootstrap (`n_boot = 5000`, `seed = 12345`). Antes convivían dos agregaciones (mediana de las muestras frente a mediana de las medianas por tamaño); se unificó en la primera. En la ventana común de 1–3 MiB da 9,64 ns en el 4650G (40,79 ciclos de núcleo) y 11,28 ns en el 5675U (48,66 ciclos), un 17,0 % más. §7.2.

### D. E3 y estadística

**P24. ¿Qué barre exactamente E3?**
8 niveles de trabajo (W = 0…64), 4 predictibilidades (`inrange`, `random_p1/p10/p50`) y 2 tamaños de array (4 KiB y 64 MiB): 64 condiciones, con `baseline`, `lfence` y `mask`, 15 bloques y 3 repeticiones. §6.3.

**P25. ¿Por qué LFENCE sube tanto con 64 MiB en W = 0?**
Porque el *baseline* puede solapar varios fallos de caché (paralelismo de memoria) y LFENCE los serializa. Es la interpretación coherente con la documentación, no una medida directa de la causa. §8, §9.2.

**P26. ¿Por qué baja con W = 8 y W = 64?**
Porque el trabajo dependiente por iteración domina el tiempo base y el coste fijo de serializar se diluye en términos relativos: +13,80 % y +22,34 % con 64 MiB en W = 64. §8.

**P27. ¿Cómo se calcula el sobrecoste y su IC?**
Mediana por bloque, cociente frente al *baseline* de la misma condición y bootstrap remuestreando bloques completos emparejados; IC = percentiles 2,5 y 97,5. §6.3, §8.

**P28. ¿Por qué bootstrap por bloques y no por observaciones?**
Porque las repeticiones de un bloque comparten temperatura, frecuencia y estado del predictor; remuestrear filas sueltas finge independencia y estrecha el IC. §6.3.

**P29. ¿No son pocas 3 repeticiones?**
Para una condición aislada sí. El diseño lo compensa con 15 bloques por condición, intercalado y 64 condiciones. La comparación 3 vs 30 repeticiones procede del E3 antiguo (variante `mask` sin comprobación de límites): +10,7 % con 3 y +1,3 % con 30; se usa solo como lección metodológica sobre el número de repeticiones. `docs/metrics.md`.

**P30. ¿Diferencia entre dispersión y precisión?**
p5–p95 describe cuánto varían las muestras; el IC95 de la mediana, cuánto puede variar la mediana estimada. Una distribución muy dispersa puede dar una mediana muy precisa si hay muchas muestras. §6.4.

### E. Incómodas y de alcance

**P31. ¿Por qué no hay Intel?**
Se dispuso de dos microarquitecturas AMD de generaciones distintas. Una máquina Intel habría permitido comparar fabricantes, pero el grupo solo tenía equipos AMD, así que no hubo campaña Intel; se declara como limitación y no se generaliza a Intel, a otras generaciones ni a cargas reales. §11 (limitación 1), §9.4.

**P32. Solo dos sesiones en la torre, ¿no es poco?**
Sí, y se declara: muestran consistencia (desviación de L1d del 0,02 %), pero no permiten estimar la variabilidad entre arranques con la potencia de las tres sesiones del 5675U. Por eso no se calcula IC entre sesiones con menos de tres. §11 (limitación 13), `docs/limitations.md`.

**P33. La L3 de Zen 3 no coincide con la documentada. ¿No invalida el método?**
No lo invalida, lo acota. Con el rango propio, Zen 2 da +4,6 % y Zen 3 +15,0 %; pero esa comparación mezcla rangos distintos (1–3 frente a 4–6 MiB). Con el mismo rango de 1–3 MiB, ambas máquinas quedan entre +4,6 y +5,8 % por encima de la guía (40,79 frente a 39 y 48,66 frente a 46), y el +15,0 % de Zen 3 se debe sobre todo a comparar rangos distintos. Esa desviación común, en torno al 5 %, es compatible con el supuesto L1d = 4, el TLB residual y la frecuencia de la parte no núcleo en un portátil; los datos no permiten decir cuál domina, y no se fuerza la coincidencia. §9.1, §11 (limitación 11).

**P34. ¿Por qué la máscara cuesta más en Zen 3 que en Zen 2?**
No se sabe con estos datos. La memoria lo dice explícitamente: la diferencia queda sin explicar y no se atribuye a una causa microarquitectónica concreta. Se descarta presentarla como conclusión. §9.2, §11 (limitación 14).

**P35. ¿Qué demuestra el modelo y qué no?**
Demuestra la lógica: con predictor de 2 bits, 16 posiciones y caché simulada, la variante base recupera el byte y LFENCE y la máscara no. No modela tiempos, frecuencia, microcódigo, topología, predictores comerciales ni eficacia. Es un resultado **[Mod]**. §5.

**P36. ¿Por qué no se evalúa la eficacia de forma sistemática en hardware?**
Por indicación del profesor, la experimentación se centró en caché y coste. Además no hay una tasa de recuperación comparable entre máquinas: depende de microcódigo, kernel y mitigaciones activas, y un 0/N solo da una cota. Solo hay una PoC ilustrativa (P44), sin repetición ni estadística. La eficacia se argumenta con ensamblador, modelo y literatura. §2, §11 (limitación 7).

**P37. ¿Y las huge pages?**
Se piden con `madvise(MADV_HUGEPAGE)` y se registra `hugepage` (`none`, `madvise`, `madvise-failed`), pero no se garantiza que el kernel las conceda ni se cambia la configuración del sistema. Quedan como trabajo futuro para separar TLB de caché. §13, `docs/limitations.md`.

**P38. ¿Por qué la PoC está en un anexo y no en resultados?**
Porque se hizo en el periodo de validación con otro protocolo y no se usa para afirmar eficacia. Ilustra el mecanismo y la diferencia entre estado arquitectónico y microarquitectónico; nada más. Anexo B.

**P39. El sistema dice «Mitigation» para `spectre_v1`. ¿No significa que no hay fuga?**
No. El valor es «usercopy/swapgs barriers and `__user` pointer sanitization»: el kernel protege casos auditados y no cubre todos los vectores de V1. Que no se observe fuga no demuestra que no pueda producirse. §10, [L] documentación de Linux.

**P40. ¿Cómo se reproduce?**
`make`, `make smoke`, `make test`, `make figures`, `make validate`. Se conservan flags, GCC, kernel, microcódigo, semillas y CSV; las figuras se generan desde los datos. Anexo E.

**P41. ¿Se puede decir que Zen 3 es «más seguro» o «más rápido»?**
No. Más rápido no es más seguro, y el trabajo mide un microbenchmark de coste, no una tasa de filtración. La conclusión correcta es relativa y condicionada: en estas dos máquinas y este bucle, LFENCE cuesta más que la máscara. §9.4.

**P42. ¿Qué pasa si el compilador convierte el `if` en `cmov`?**
Que desaparece el salto condicional y el ejemplo deja de ser representativo del ataque. Por eso el *baseline* se compila con `-fno-if-conversion` y el ensamblador se verifica con `objdump` y con tests. §4.2, §9.3.

**P43. ¿Por qué no se resta el coste del temporizador?**
Porque restarlo en silencio introduce un sesgo que el lector no puede auditar. Se publica como distribución aparte (300.000 muestras) y se compara con la meseta de L1d; en accesos pequeños puede ser del mismo orden. `docs/metrics.md`, `docs/limitations.md`.

**P44. ¿Funcionó la PoC en hardware?**
Sí, de forma ilustrativa y solo en el Ryzen 5 PRO 5675U: el 4650G no se probó. Fue una sola ejecución (`run` 0) de 40 bytes, con entrenamiento 5, umbral 80 y `-O2`; recuperó 40/40 bytes en la variante base y 0/40 con LFENCE y 0/40 con la máscara. Con la máscara, el valor más rápido (`guess`) fue siempre 1, la línea del índice acotado, como predice el modelo (Tabla 2). El secreto (`src/spectre.h`) es el texto ASCII `Spectre V1 test secret 0123456789ABCDEF!`, que no contiene el byte 1, así que ese `guess` = 1 no puede contar como acierto. El umbral de 80 ciclos TSC es un valor fijo del script, no derivado de E1; queda entre las medianas de acierto (46) y fallo (276) del 5675U en la Tabla de calibración y es más estricto que el umbral calibrado (138). El modelo y la PoC son independientes: el modelo es determinista y la PoC es una medida; que coincidan (40/40, 0/40, 0/40) es una comprobación cualitativa, no una validación. Los CSV están en `data/ryzen5pro5675u/e2_ryzen5pro5675u_{baseline,lfence,mask}.csv`. No es una prueba de eficacia: una ejecución sin repetición no permite estimar una tasa ni un IC; habría que repetirla (p. ej., 30 ejecuciones) en ambas máquinas. Anexo B.

---

## 6. Puntos débiles y defensa

| Debilidad | Cómo defenderla (sin esconderla) | Qué haría falta para cerrarla |
|---|---|---|
| Solo dos microarquitecturas y un fabricante | Se comparan dos generaciones de AMD. El profesor sugirió aprovechar distintas generaciones «si disponéis»; no exigió un mínimo. Una campaña Intel habría añadido comparación de fabricante, pero el grupo solo tenía equipos AMD. | Tercera máquina, preferiblemente Intel, con el mismo protocolo y TSC medido. |
| Dos sesiones en el 4650G | Consistencia altísima (L1d al 0,02 %), pero sin IC entre arranques. | Más arranques y sesiones. |
| L1d = 4 ciclos es supuesto | Se declara en la tabla y en las limitaciones; la fila L1d solo fija la escala. | PMU o contadores de hardware para validar latencias. |
| L3 frente a la media documentada | Con el rango propio Zen 3 da +15,0 %; con el mismo rango 1–3 MiB ambas quedan entre +4,6 y +5,8 % (40,79 / 48,66 frente a 39 / 46), con causa no identificada. | PMU, *huge pages* y control de frecuencia no núcleo. |
| Máscara Zen 3 > Zen 2 sin explicar | Se presenta como resultado, no como interpretación; no se atribuye causa. | Experimentos dirigidos con PMU y variantes de código. |
| Frecuencia no controlada (`powersave`) | La validez se decide por L1d bajo carga, no por el log en reposo. | Gobernador fijo con privilegios y turbo desactivado. |
| TLB mezclado con caché | Ventana de L3 limitada a 6 MiB y advertido en cada lectura de la curva. | *Huge pages* garantizadas y contadores de *page walk*. |
| Microbenchmark, no carga real | El sobrecoste es una cota para ese bucle; no se extrapola. | Medir una aplicación real instrumentada. |
| No se mide eficacia | Se argumenta con ensamblador, modelo y literatura; se declara como limitación. | Campaña E2 con R ≥ 50 y comparación entre máquinas; repetir la PoC (p. ej., 30 ejecuciones) en ambas para estimar una tasa con IC. |
| El modelo no predice magnitudes | Es un modelo lógico, no de tiempos; se usa para explicar y comparar variantes. | Modelo temporal calibrado con PMU. |
| L2 del 5675U: 6,72 (sesión canónica) frente a 6,47 (mediana de las tres sesiones) | La Tabla 4 usa una sesión canónica por máquina para que la comparación sea reproducible; no es el agregado de las tres sesiones válidas del 5675U. Si preguntan, el agregado 6,47 está en las tablas extendidas; la tabla principal prioriza una sesión comparable. | Fijar y documentar el criterio de agregación por nivel. |

**Frase de cierre para la defensa:** «Medimos coste, no eficacia; en estas dos máquinas y este bucle, LFENCE es mucho más caro que la máscara, la máscara no es gratis y la diferencia entre Zen 2 y Zen 3 queda sin explicar».

---

## 7. Reparto de exposición

Propuesta para tres personas; los tiempos son orientativos y se ajustan al límite de la asignatura.

| Bloque | Contenido (§) | Responsable | Tres cifras que debe decir sin mirar | Pregunta trampa que le toca |
|---|---|---|---|---|
| 1. Fundamento y mecanismo | §1–§5 + anexo A | Alejandro Blanco | 256 candidatos; ×512; MSR `0xC0011029` | «¿Qué demuestra el modelo y qué no?» (P35) |
| 2. Máquinas, E1 y tiempo | §6.1–6.2, §7, TSC | Alejandro Gonzalo | 2295,68 / 3693,04 MHz; 10,02 ns; 3,49 / 2,13 ciclos TSC | «Si la resolución es 10 ns, ¿cómo mides L1d?» (P18) |
| 3. E3, discusión y límites | §8–§13 | Daniel del Molino | +208,78 % vs +7,39 %; +553,09 % vs +1,55 %; 40,79 / 48,66 ciclos (1–3 MiB) | «La máscara cuesta más en Zen 3, ¿por qué?» (P34) |

**Reparto de preguntas transversales:** estadística y bloques → bloque 3; TSC y conversión → bloque 2; ensamblador y compilador → bloque 1; alcance, ética y reproducibilidad → quien cierre.

**Guion de 30 segundos por bloque:**
1. «Un salto mal predicho deja una línea en caché; el estado arquitectónico se restaura, la caché no».
2. «Cada máquina tiene su TSC y su meseta; sin normalizar, los ciclos no se comparan».
3. «LFENCE es mucho más caro: en la selección va de +13,80 % a +553,09 %, mientras que la máscara va de +0,07 % a +22,43 %; en W = 0 la diferencia es de decenas a cientos de veces el sobrecoste de la máscara, según la condición. La máscara no es gratis y depende de la carga».

---

## Aviso de trazabilidad

- Todo lo marcado **[M]** sale de `data/derived/` y `report/`; lo marcado **[L]** de `docs/bibliografia.md`; **[Mod]** de §5 de la memoria; **[S]** de las limitaciones 10 y 11.
- **CCD** no aparece en la memoria: se incluye como contexto estándar y así se indica.
- **Prefetcher** solo se menciona en `docs/metrics.md` (justificación de Sattolo), no en la memoria.
- La sigla **MLP** no se usa en la memoria, que dice «paralelismo de memoria».
- No hay valores de **IQR** ni resultados de **E2 en hardware** en las fuentes consultadas: no se citan cifras de ellos.
- El reparto de exposición y los tiempos son una propuesta, no un dato de las fuentes.
