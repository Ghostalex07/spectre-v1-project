# Plan de ampliación — Parte 2 (con privilegios)

> Continuación de `docs/ampliacion.md`. La parte 1 (fases 0–11) **ya está hecha**
> en la rama `ampliacion`. Esta parte 2 añade las fases **12–20**, mucho más
> ambiciosas, que necesitan permisos de administrador (`sudo`), instalar algún
> programa (Clang, perf) y, en una fase, tocar temporalmente las mitigaciones del
> kernel. Todo sobre **tu propio portátil** y **tu propio proceso**: no se ataca
> a nadie ni a otros programas.
>
> OpenCode: este documento es tu guion para la parte 2. Sigue `AGENTS.md` salvo
> en lo que esta parte autoriza expresamente (sección 2). La regla de alcance no
> cambia: **solo Spectre V1, contra el secreto del propio programa, en máquinas
> del grupo.**

---

## 0. Qué conseguimos con privilegios

Hasta ahora todo se midió sin tocar el sistema, y eso dejó cuatro límites que
`sudo` permite quitar:

| Límite de la parte 1 | Qué lo arregla (parte 2) |
|---|---|
| No sabíamos *por qué* cuesta cada defensa, solo cuánto | **perf**: contar fallos de predicción, fallos de caché, ciclos e instrucciones de cada variante (Fase 14) |
| La frecuencia variaba al calentarse → comparaciones en ns aproximadas | **Frecuencia fija** con `cpupower` (Fase 15) |
| No se midió la defensa de Clang (no estaba instalado) | **Instalar Clang** y medir SLH (Fases 12–13) |
| No sabíamos si las mitigaciones del propio Linux ya frenan el ataque | **Mitigaciones ON/OFF** (Fase 16) |

Y además abre experimentos nuevos: páginas grandes garantizadas, tamaño de línea
de caché, y un ataque E2 afinado con medidas limpias.

Objetivo: dejar el trabajo a un nivel en el que las conclusiones de la memoria no
solo se confirman, sino que se **explican con contadores de hardware**.

---

## 1. Lo que ya está hecho (no se repite salvo que se diga)

Fases 0–11, en la rama `ampliacion`, último commit conocido `2ddd605`:
E3 v2, frecuencia real, L3 vs TLB, ataque E2 (100 % / 0 %), barrido de
entrenamiento, estudio de compilador (solo GCC), mapa de caché, heatmaps, térmico
e informe. Resultados en `report/ampliacion/resultados.md` y `resumen.md`.

Lo entregado sigue **congelado** y no se toca nunca:
`entrega-memoria-v17`, `entrega-presentacion-v10`, y `report/{latex,entrega,presentacion}`.

---

## 2. Autonomía y permisos (parte 2)

Se parte de la sección 2 de la parte 1 y se **añade** esto:

### 2.1 Uso de `sudo` — cómo

- OpenCode puede usar `sudo` **solo para lo que este documento indica** (instalar
  Clang y perf, fijar la frecuencia, páginas grandes, perf counters, y la fase de
  mitigaciones).
- **La contraseña la pones tú.** Cuando un comando necesite `sudo`, OpenCode
  **para y te pide que la escribas tú en la terminal**, o que ejecutes tú el
  comando y le confirmes. OpenCode **nunca** guarda la contraseña en un archivo,
  ni en un commit, ni en la bitácora, ni la escribe en claro en ningún sitio.
- Si no estás delante para dar la contraseña, OpenCode **salta esa fase**, lo
  apunta y sigue con las que no necesitan privilegios.

### 2.2 Instalar programas — cómo

- OpenCode puede instalar **solo** `clang` y las herramientas de perf
  (`linux-tools` / `perf`) y, si hace falta, `cpupower` (suele venir en
  `linux-tools`). Te dice el comando exacto antes y lo lanza con tu `sudo`.
- Cualquier otro programa: para y pregunta.

### 2.3 Lo que sigue estando prohibido (no cambia)

- Tocar `main`, las etiquetas `entrega-*` o `report/{latex,entrega,presentacion}`.
- Salirse del alcance: otra variante de Spectre, Meltdown, atacar otro proceso,
  otro usuario o el kernel. El ataque E2 **siempre** es contra el secreto del
  propio programa.
- Borrar datos de referencia o `references/`.
- Dejar el sistema en un estado inseguro sin restaurarlo (ver Fase 16).

### 2.4 Rama, checkpoints y bitácora

Igual que en la parte 1: todo en la rama `ampliacion`, un commit por fase, marca
en `report/ampliacion/estado.txt` y registro en `report/ampliacion/BITACORA.md`.
Las fases 12–20 continúan la misma numeración de `estado.txt`.

---

## 3. Antes de empezar (tu parte)

- Portátil **enchufado**, modo de energía normal.
- Cierra todo lo pesado y no lo uses mientras mide.
- **Quédate cerca al principio:** las primeras fases te pedirán la contraseña de
  `sudo` una o dos veces. Una vez instaladas las herramientas y fijada la
  frecuencia, el resto puede ir solo.
- Para la Fase 16 (mitigaciones) hace falta **reiniciar** el portátil; esa fase
  te avisa y te guía. Déjala para cuando puedas reiniciar.

---

## 4. Fases 12–20

### Fase 12 · Instalar las herramientas
**Objetivo:** dejar Clang y perf listos.
**Qué hace OpenCode:** comprueba si `clang` y `perf` están; si faltan, te enseña el
comando (`sudo apt install clang linux-tools-$(uname -r)` o equivalente) y lo lanza
con tu contraseña. Comprueba que `clang --version` y `perf --version` responden.
**Salió bien si:** ambos responden, o queda anotado que no se pudieron instalar.

### Fase 13 · La defensa de Clang (SLH), completa
**Qué saber:** cómo se compara la defensa automática de Clang
(`-mspeculative-load-hardening`, SLH) con LFENCE y la máscara, en **coste** y en
**eficacia**.
**Por qué:** la memoria la citaba como comparación pendiente; la parte 1 no la
pudo medir por falta de Clang.
**Qué hace OpenCode:**
- Añade una variante `slh` al harness: compila el bucle de E3 y el ataque E2 con
  `CC=clang` y el flag SLH (siguiendo el patrón de `VARIANT_LFENCE`/`VARIANT_MASK`
  de `src/spectre.h`), con su test en `tests/`.
- Mide el **coste** de SLH con el mismo barrido de la Fase 1 (4 KiB y 64 MiB).
- Mide la **eficacia** de SLH con el método de la Fase 4 (muchas repeticiones del
  ataque, tasa con IC95).
**Salió bien si:** SLH aparece junto a LFENCE y la máscara en las tablas de coste y
de eficacia, con una frase de dónde encaja (¿más cerca de LFENCE o de la máscara?).

### Fase 14 · El *porqué* del coste: contadores de hardware (perf)
**Qué saber:** por qué LFENCE cuesta tanto, por qué la máscara cuesta más en Zen 3,
y qué distingue a cada defensa por dentro.
**Por qué:** hasta ahora medíamos tiempo; perf mide **causas**.
**Qué hace OpenCode:**
- Con tu `sudo`, baja temporalmente el candado de perf:
  `sudo sysctl kernel.perf_event_paranoid=-1` (lo **restaura** al terminar la fase
  al valor que tenía).
- Mide con `perf stat` cada variante (baseline, lfence, mask, y slh si existe) en
  condiciones elegidas (4 KiB y 64 MiB, varios W), contando: `cycles`,
  `instructions`, `branch-misses`, `cache-misses` y, si están, contadores de
  accesos a memoria pendientes.
- Calcula IPC (instrucciones por ciclo) y relaciona: LFENCE debería mostrar **IPC
  bajo** (serializa) y **menos accesos en paralelo**; la máscara, **más
  instrucciones por iteración** pero IPC normal.
**Salió bien si:** una tabla «variante → ciclos, IPC, fallos de predicción, fallos
de caché» y una explicación con datos de por qué cada defensa cuesta lo que cuesta.
Si perf no da algún contador en esta CPU, se apunta y se usa lo que haya.

### Fase 15 · Medidas a frecuencia fija (sin throttling)
**Qué saber:** repetir E1 y E3 con la frecuencia **clavada**, para que las
comparaciones en ns sean exactas y desaparezca la variación térmica.
**Por qué:** en la parte 1 la frecuencia variaba ~1,3 %; fijándola, el límite
desaparece.
**Qué hace OpenCode:**
- Con tu `sudo`, pone el gobernador en `performance` y, si se puede, fija una
  frecuencia estable y **desactiva el boost**
  (`cpupower frequency-set` / `echo 0 > .../boost`). Guarda los valores previos y
  los **restaura** al terminar.
- Comprueba con `core_freq` que la frecuencia es plana (Fase 2) y relanza E1
  jerárquico y una sesión de E3.
- Compara las latencias en ns con las de frecuencia libre: ¿cambian las
  conclusiones de la L3 (+17 %) o del coste de las defensas?
**Salió bien si:** tabla «libre vs fija» y conclusión de si algo cambia al quitar
la variabilidad de frecuencia.

### Fase 16 · Mitigaciones del kernel: ON vs OFF (reiniciando)
> **Fase delicada.** Cambia temporalmente la seguridad del portátil y necesita
> **dos reinicios**. Es reversible y OpenCode te guía paso a paso. Hazla solo
> cuando puedas reiniciar y restaurar al final.

**Qué saber:** si las mitigaciones que trae Linux/el microcódigo **por sí solas**
ya cambian el ataque E2 o el coste de nuestras defensas.
**Por qué:** es una pregunta central del tema y la memoria no la responde.
**Qué hace OpenCode (contigo):**
1. **Estado ON (actual):** guarda el volcado de
   `/sys/devices/system/cpu/vulnerabilities/*` (ya lo captura `collect_env.sh`) y
   mide E2 (tasa) y E3 (coste) tal cual.
2. Te **da el comando y las instrucciones** para arrancar con `mitigations=off`
   (editar la línea del kernel en GRUB; OpenCode te explica cómo y cómo
   deshacerlo) y te pide que **reinicies**.
3. **Estado OFF:** tras reiniciar, vuelve a guardar el volcado de vulnerabilidades
   (debe mostrar «Vulnerable») y repite E2 y E3.
4. Te guía para **restaurar** `mitigations=on` (quitar el parámetro) y
   **reiniciar otra vez**. Comprueba que el volcado vuelve a mostrar mitigado.
**Qué se compara:** ¿sube la tasa del ataque con las mitigaciones OFF? ¿cambia el
coste de LFENCE/máscara? (Nuestras defensas son de software en el propio binario,
así que deberían seguir funcionando; lo interesante es el efecto sobre baseline.)
**Reglas de seguridad de esta fase:**
- OpenCode **no** edita GRUB ni reinicia por su cuenta: te da los comandos y los
  haces tú.
- **No se deja el portátil con `mitigations=off`.** La fase no se da por terminada
  hasta que el volcado confirma que las mitigaciones están **de nuevo activas**.
- Si algo sale raro, el estado seguro es `mitigations=on`.
**Salió bien si:** tabla «mitigaciones ON vs OFF» para E2 y E3, conclusión, y
confirmación escrita en la bitácora de que el portátil quedó **con mitigaciones
activas**.

### Fase 17 · Páginas grandes garantizadas
**Qué saber:** rehacer la separación L3 vs TLB (Fase 3) con páginas de 2 MiB
**garantizadas**, no solo pedidas con `madvise`.
**Qué hace OpenCode:** con tu `sudo`, reserva páginas grandes
(`sysctl vm.nr_hugepages=...`), relanza E1 jerárquico usándolas, y las **libera** al
terminar. Compara con el resultado de la Fase 3.
**Salió bien si:** confirma (o corrige) hasta qué tamaño llega la L3 con páginas
grandes garantizadas.

### Fase 18 · Tamaño de línea y asociatividad de la caché
**Qué saber:** medir el tamaño de línea (se espera 64 bytes) y, si se puede, la
asociatividad de cada nivel.
**Qué hace OpenCode:** barrido de *stride* en E1 (saltos de 16, 32, 64, 128... bytes)
buscando dónde deja de crecer el tiempo (eso marca la línea), y, con perf, los
fallos de caché por *stride*. Script de análisis nuevo con su test.
**Salió bien si:** «tamaño de línea detectado: X bytes» y, si sale, una estimación
de asociatividad.

### Fase 19 · Ataque E2 afinado y a frecuencia fija
**Qué saber:** con la frecuencia clavada (Fase 15) y perf disponible, llevar el
ataque E2 a su mejor forma y medir bien su **ancho de banda** y su **tasa de
error por bit**.
**Qué hace OpenCode:** barrido fino de `attempts` y `train` buscando el punto de
máxima velocidad con 100 % de acierto; mide bytes/segundo y, si falla algún byte,
en qué bit falla. Siempre contra el secreto del propio programa.
**Salió bien si:** «mejor ancho de banda X bytes/s con attempts=A, train=T» y, si
hay errores, su patrón.

### Fase 20 · Informe extendido v2 y cierre
**Qué hace OpenCode:** reescribe `report/ampliacion/resumen.md` juntando parte 1 y
parte 2, con una sección nueva «lo que explican los contadores» y otra «efecto de
las mitigaciones del kernel». Opcional: un LaTeX propio en `report/ampliacion/`
(sin tocar la memoria entregada). Actualiza la lista de límites que quedan.
**Salió bien si:** informe de 8–12 páginas que se sostiene solo y deja claro qué se
respondió y qué no.

---

## 5. Prompt maestro de la parte 2 (lánzalo una vez)

Deja `ampliacion2.md` en la raíz del proyecto y pega esto en OpenCode cuando estés
cerca para dar la contraseña y puedas reiniciar más tarde:

```text
Lee AGENTS.md, docs/ampliacion.md y ampliacion2.md ENTEROS. La parte 1 (fases
0–11) ya está hecha en la rama ampliacion. Mueve ampliacion2.md a
docs/ampliacion2.md en esa misma rama (haz checkout de ampliacion primero; si no la
tienes local, tráela de origin).

Vas a ejecutar las fases 12–20 de forma autónoma, con estas autorizaciones de la
sección 2 de ampliacion2.md: puedes usar sudo SOLO para lo que indica el documento,
y SOLO pidiéndome tú la contraseña en la terminal en el momento (nunca la guardes en
un archivo, commit ni bitácora); puedes instalar clang y perf con mi sudo; trabajas
solo en la rama ampliacion, un commit por fase, con estado.txt y BITACORA.md.

El portátil es ryzen5pro5675u, enchufado y sin nada abierto. Estoy cerca para dar
la contraseña.

Orden: Fase 12 (instalar), 13 (SLH de Clang), 14 (perf: el porqué del coste), 15
(frecuencia fija), 17 (páginas grandes), 18 (línea de caché), 19 (E2 afinado), 20
(informe). La Fase 16 (mitigaciones ON/OFF) la dejas para el final y me AVISAS antes
de empezarla, porque necesita que yo edite GRUB y reinicie dos veces; guíame paso a
paso y no la des por terminada hasta confirmar en la bitácora que el portátil quedó
con las mitigaciones ACTIVAS otra vez.

Reglas: cualquier cosa que cambie el estado del sistema (frecuencia, perf_paranoid,
hugepages, mitigaciones) la restauras al valor previo al terminar su fase y lo
apuntas. No toques main, las etiquetas entrega-*, ni report/{latex,entrega,
presentacion}. El ataque E2 es siempre contra el secreto del propio programa. Si no
estoy para dar la contraseña, salta la fase que la necesite, apúntalo y sigue. Si
clang o un contador de perf no están disponibles, lo documentas y sigues.

Escribe todo en report/ampliacion/resultados.md (no inventes nada) y, al terminar o
al pararte, un resumen en palabras sencillas en la bitácora y en un mensaje.
```

Si prefieres ir fase a fase: «haz solo la Fase N de docs/ampliacion2.md de forma
autónoma y párate al terminar».

---

## 6. Tu parte: revisar

Igual que en la parte 1, pero con dos comprobaciones extra de seguridad:

1. `report/ampliacion/BITACORA.md` y `resultados.md`: qué pasó y los números.
2. `make test` pasa; hay un commit por fase; etiquetas `entrega-*` intactas.
3. **Seguridad del sistema** (importante tras las fases con `sudo`):
   - Frecuencia: el gobernador y el boost han vuelto a su estado normal
     (`cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor`).
   - perf: `cat /proc/sys/kernel/perf_event_paranoid` volvió a su valor previo.
   - Páginas grandes: `cat /proc/sys/vm/nr_hugepages` volvió a 0 (o a lo que
     tenías).
   - **Mitigaciones (lo más importante):**
     `cat /sys/devices/system/cpu/vulnerabilities/spectre_v1` debe decir que está
     **mitigado**, no «Vulnerable». Si dice «Vulnerable», quita `mitigations=off`
     de GRUB y reinicia.
4. «Salió bien si…» de cada fase.

**Cuándo pedir revisión externa** (a Claude): tras la Fase 14 (la explicación con
perf es lo más fácil de malinterpretar) y tras la Fase 16 (para confirmar que la
comparación ON/OFF está bien hecha y el sistema quedó seguro).

### Lista de control (parte 2)

- [ ] Fase 12 · Instalar Clang y perf
- [ ] Fase 13 · Defensa SLH de Clang (coste + eficacia)
- [ ] Fase 14 · perf: el porqué del coste
- [ ] Fase 15 · Medidas a frecuencia fija
- [ ] Fase 16 · Mitigaciones ON vs OFF (y restauradas)
- [ ] Fase 17 · Páginas grandes garantizadas
- [ ] Fase 18 · Tamaño de línea y asociatividad
- [ ] Fase 19 · Ataque E2 afinado
- [ ] Fase 20 · Informe extendido v2
- [ ] **Sistema restaurado:** frecuencia, perf, hugepages y mitigaciones en estado normal
