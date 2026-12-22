# Limitaciones del trabajo

Este documento fija qué se puede afirmar con los datos del repositorio y qué
queda fuera. Sirve para el informe y para responder en la defensa sin
sobreinterpretar los resultados.

## 1. Alcance del ataque

- Se estudia **Spectre V1 en un único proceso**: el atacante y la víctima
  comparten espacio de direcciones y el atacante puede ejecutar código y medir
  tiempos.
- No se cubren Meltdown, Spectre V2, Spectre-BHB, variantes entre procesos,
  ataques contra el kernel ni escapes de sandbox.
- El secreto es **sintético y conocido por el diseño del experimento**. El
  objetivo es medir si se filtra, no demostrar un robo de datos reales.
- El PoC usa un patrón de entrenamiento controlado. Un atacante real no siempre
  controla el predictor con esa precisión.

## 2. Cobertura de hardware

- La campaña aspira a **2–3 microarquitecturas**, no a un estudio exhaustivo de
  todos los procesadores x86-64.
- Los resultados dependen de la CPU, el **microcódigo**, el kernel, las
  mitigaciones activas y la versión de GCC. Cambiar cualquiera de ellos puede
  cambiar la tasa de recuperación y el sobrecoste.
- Una máquina virtual no es una medida fiable de la microarquitectura: el
  hipervisor puede cambiar la temporización, el scheduling y la topología. Los
  datos de VM se excluyen de la comparación principal.
- Si una máquina no filtra, se documenta como resultado negativo. Un `0/N` es
  una cota superior (`≈3/N` al 95 %), no una prueba de que el ataque sea
  imposible en esa CPU.

## 3. Mitigaciones estudiadas

- Solo se comparan **LFENCE** y **enmascarado de índices**.
- No se evalúan `array_index_nospec`, retpoline, IBRS/IBPB, STIBP, honeypots ni
  las mitigaciones que aplica el kernel de Linux.
- `-mspeculative-load-hardening` de Clang se menciona como comparación
  conceptual con el enmascarado manual; no forma parte de la campaña medida.
- LFENCE se coloca después de la comprobación de límites y antes del acceso
  vulnerable. Otras colocaciones pueden tener otro coste y otra eficacia.
- El enmascarado se implementa con una máscara dependiente de datos. Si el
  compilador lo transforma en un salto o lo elimina, la variante deja de ser
  válida; por eso se revisa el ensamblador.
- En el **E3 legacy** (`src/e3_mitigations.c`, que usa `src/spectre.h`) la
  variante `mask` no conserva el salto condicional. Eso solo es aceptable
  porque allí todos los índices están en rango; no se usa para comparar
  variantes con índices fuera de rango ni se mezcla con el barrido nuevo.
- El coste medido es el de este bucle microbenchmark, no el de una aplicación
  completa.

## 4. Medición y ruido

- `rdtscp` y `clflush` permiten medir, pero no son un reloj perfecto: la
  frecuencia puede variar, el TSC puede no ser invariante en todos los equipos y
  el sistema operativo puede interrumpir.
- Se fija el proceso a un núcleo físico con `taskset`, se procura que el hermano
  SMT esté inactivo y se usa el gobernador `performance` cuando es posible. No
  siempre se puede garantizar en máquinas compartidas.
- El umbral de E1 es **por máquina**. Copiar el umbral de otro equipo invalida
  la comparación.
- Las medianas y los intervalos bootstrap describen la precisión de la
  estimación en las condiciones medidas; no eliminan el sesgo del montaje.
- Las repeticiones son finitas. Las diferencias pequeñas de sobrecoste pueden
  quedar dentro del ruido y no deben presentarse como concluyentes.

### 4.1 Coste del temporizador

- `rdtscp` mide ciclos de referencia (TSC), no necesariamente ciclos de núcleo.
  Con turbo o cambios de frecuencia, la conversión no es exacta.
- La secuencia `lfence; rdtscp; ...; lfence; rdtscp` tiene un coste propio. E1
  jerárquico mide ese intervalo vacío en un CSV aparte y **no lo resta** de las
  latencias. Así el lector puede juzgar cuánto pesa en los tamaños pequeños.
- En un acceso a L1d de pocos ciclos, el coste del temporizador y el ruido del
  sistema pueden ser del mismo orden. No se deben presentar diferencias de uno
  o dos ciclos como una característica estable de la microarquitectura.

### 4.2 Frecuencia entre sesiones

- Las lecturas `cpu MHz` y `scaling_cur_freq` de `freq_*.log` se toman con el
  núcleo en reposo entre bloques. Con el gobernador `powersave` no representan
  la frecuencia durante la medida: en el 4650G cambian hasta un 45 % entre el
  principio y el final (por ejemplo, 4259 → 2382 MHz) y discrepan entre sí.
  Por eso **no se usan como criterio de validez**.
- El criterio es la **meseta de L1d** de E1 jerárquico: una latencia fija en
  ciclos de núcleo. Una sesión es válida si su meseta no difiere más del 3 % de
  la mediana de las sesiones de esa máquina. Las dos sesiones del 4650G quedan
  dentro del 0,02 %; con el criterio antiguo de frecuencia en reposo habrían
  quedado inválidas, así que el veredicto cambia y se documenta. La
  `20261124-200944` del 5675U queda fuera y sigue además excluida manualmente.
- Las latencias se miden en ciclos de TSC. Si el TSC avanza a frecuencia
  constante, una sesión a menor frecuencia puede mostrar más ciclos para el
  mismo trabajo. Por eso no se mezclan sesiones inválidas y no se comparan
  ciclos absolutos entre máquinas.
- La meseta de L3 es anómala en la sesión lenta: ~298 ciclos/carga frente a
  ~29 en las rápidas. No se presenta un valor agregado ni un IC entre sesiones
  para esa sesión; se muestran los valores por sesión y se investiga como
  limitación.
- Con menos de tres sesiones válidas no se calcula un IC entre sesiones. El
  bootstrap de una sola sesión describe la precisión dentro de esa sesión, no
  la variabilidad entre arranques.

### 4.3 TLB y páginas grandes

- El pointer chasing recorre una página distinta cada 4 KiB. En working sets
  grandes, parte de la latencia puede venir de **fallos de TLB** (page walks) y
  no solo de la jerarquía de caché. Las mesetas de L2/L3 y memoria deben
  interpretarse con esta cautela.
- `madvise(MADV_HUGEPAGE)` puede reducir esos efectos, pero no se garantiza que
  el kernel entregue páginas grandes. La columna `hugepage` registra si se pidió
  y si la llamada tuvo éxito; no se usan páginas grandes privilegiadas ni se
  cambia la configuración del sistema.
- Un working set que cabe en caché pero no en TLB puede mostrar una latencia
  mayor que la de un nivel superior; por eso el criterio de mesetas usa una
  ventana central y no un único punto.
- La L3 se limita a `min(0,75·C, 6 MiB)`. En el 5675U la ventana antigua
  llegaba a 12 MiB y daba 30,26 ciclos; la nueva, 4–6 MiB, da 28,15. La
  diferencia es compatible con fallos de TLB en la cola de la ventana antigua.
  Las guías de AMD documentan 2048 entradas de L2 DTLB para páginas de 4 KiB
  en Zen 3 [8] §2.7.2 y en Zen 2 [7] §2.7.2, es decir, 8 MiB en ambas. El
  tamaño exacto para otras configuraciones no se generaliza.

### 4.4 Asociatividad de la caché

- No se puede afirmar la asociatividad de L3 con este método: con el stride de 1 MiB (16 vías supuestas) no aparece salto al pasar a 17 direcciones y la mediana se queda en 5–8 ciclos TSC por acceso, pese a usar 32 MiB en páginas grandes (`anon_hugepages_kb` = 32768). Se puede afirmar que L1d y L2 tienen **8 vías** cada una: los saltos 8→9 son claros (2,2→6,5 y 2,1→37,6 ciclos TSC por acceso).
- El método asume 8 vías en L1d y L2 y 16 en L3 para fijar los strides (4 KiB, 64 KiB y 1 MiB); si la asociatividad real fuera otra, el conjunto de conflicto no sería el mismo. En L2 y L3 depende de disponer de páginas grandes (`madvise(MADV_HUGEPAGE)`) para conservar los bits físicos de índice; en L1 basta el offset dentro de la página.
- La detección se limita al `ryzen5pro5675u` medido; no se generaliza a otras máquinas sin repetir la medida. Los picos aislados de una sola vía se descartan exigiendo que el salto se sostenga en `k+2` y se ignoran los saltos por debajo de los niveles inferiores (k < 8 en L2, k < 16 en L3).

## 5. Código y compilador

- El comportamiento depende de las optimizaciones. La campaña principal usa
  `-O2` y `-O0` queda como control; no se mezclan en las mismas figuras.
- E2/E3 usan `-fno-if-conversion -fno-if-conversion2` y funciones `noinline`
  para conservar el salto condicional. Aun así, el ensamblador se verifica con
  `objdump`.
- Cambiar el compilador, la versión de GCC o los flags puede cambiar el
  ensamblador y, con ello, la fuga y el coste.
- El modelo conceptual de `analysis/simulate_spectre.py` explica el mecanismo;
  no sustituye una medida de hardware.

## 6. Estadística

- La tasa de recuperación se estima sobre `B` bytes y `R` ejecuciones. Con
  pocas repeticiones el intervalo de confianza es ancho.
- Wilson es una aproximación para proporciones; el bootstrap de la mediana es
  una aproximación por remuestreo. Ninguno corrige un diseño experimental
  sesgado.
- Un `success=1` con margen pequeño puede ser ruido. Por eso se reporta
  `score1 - score2`, la tasa `unclear` y el margen, no solo el acierto.
- Los resultados de una microarquitectura no se generalizan sin más a otra.

## 7. Validez externa

- El montaje es de laboratorio: arrays pequeños, secreto conocido, atacante
  local y sin defensas adicionales.
- No se modela un adversario real, ni ASLR, ni sandboxing, ni un servicio
  remoto.
- Las conclusiones son sobre el mecanismo y sobre el coste relativo de dos
  mitigaciones en las máquinas medidas, no una auditoría de seguridad de un
  producto.

## 8. Cómo formular las conclusiones

- No escribas “este procesador no es vulnerable”. Escribe “en este microcódigo,
  este kernel y este tamaño de muestra no se observó la fuga”.
- No escribas “esta mitigación no tiene coste”. Escribe “el sobrecoste medido
  fue X, con IC Y, en este bucle y estas condiciones”.
- La ausencia de un comportamiento observable no demuestra que no pueda
  producirse. Es una cota superior bajo las condiciones del experimento.
- E2 en hardware, si se ejecuta, es una observación de anexo. No es la base de
  la conclusión de E3 ni demuestra eficacia universal.
- Si el sobrecoste de una variante cae dentro del ruido, dilo: no fuerces una
  diferencia que los datos no sostienen.

## 9. Limitaciones específicas de las métricas

- **TSC frente a ciclos reales.** `rdtscp` cuenta ciclos de referencia a
  frecuencia constante, no ciclos reales del núcleo. Como no se puede fijar la
  frecuencia ni desactivar el turbo sin privilegios, los valores absolutos en
  “ciclos” dependen de la frecuencia efectiva. Por eso las comparaciones
  relativas dentro de un mismo bloque intercalado son más robustas que los
  valores absolutos. `src/tsc_freq.c` estima la frecuencia TSC para convertir a
  nanosegundos. Las dos máquinas actuales ya están medidas (2295,68 y 3693,04
  MHz); si falta en una máquina futura, la comparativa muestra
  **PENDIENTE: medir frecuencia TSC**. La resolución efectiva de E1 calibración
  es de ~10 ns (pasos TSC de 23 y 37 ciclos), suficiente para separar acierto y
  fallo pero no para medir la latencia de un acierto; esa latencia se obtiene
  con pointer chasing, que promedia millones de cargas.
- **Coste del temporizador.** Las latencias de E1 incluyen el coste de `rdtscp`
  y de las barreras. Se publica aparte y no se resta silenciosamente; cualquier
  valor “corregido” debe presentarse junto al bruto y explicar la corrección.
- **TLB en conjuntos grandes.** Para tamaños de trabajo grandes, la latencia
  medida incluye fallos de TLB y recorridos de tabla de páginas; el escalón de
  DRAM no es “latencia de DRAM pura”.
- **Microbenchmark de E3.** El bucle de E3 mide un patrón muy concreto con
  índices preparados y trabajo dependiente acotado. Sus sobrecostes son cotas
  para ese bucle, no el coste de LFENCE o de la máscara en una aplicación real.
- **Modelo E2.** El modelo conceptual demuestra la lógica del mecanismo (estado
  arquitectónico restaurado frente a huella microarquitectónica persistente, y
  cómo LFENCE y el enmascarado la cortan), no su eficacia ni su magnitud en
  hardware real.
- **Ausencia de comportamiento observable.** Como recuerda el profesor, la
  ausencia de un comportamiento observable no implica que no pueda producirse.
  Un `0/N` es una cota superior en esas condiciones, no una prueba de
  imposibilidad.
- **Diferencias entre máquinas.** Pueden deberse a microcódigo, kernel,
  compilador, mitigaciones activas o configuración del sistema, no solo a la
  microarquitectura. Por eso se registra la ficha de entorno y se reporta junto
  a los resultados.

## 10. Ética y seguridad

- Todas las pruebas se ejecutan en máquinas propias o del grupo, en un entorno
  controlado y sin `sudo`.
- No se desactivan mitigaciones del sistema ni se ataca infraestructura de
  terceros.
- El repositorio se aloja en GitHub; su visibilidad la decide el grupo. El
  material de referencia es de solo lectura.
