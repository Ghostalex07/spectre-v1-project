# Plan de ampliación — Parte 3 (sin reiniciar)

> Tercera tanda. Continúa `docs/ampliacion.md` (fases 0–11) y `docs/ampliacion2.md`
> (fases 12–20), ya hechas y fusionadas en `main`. Añade las fases **21–30**.
>
> **Regla de esta parte:** nada que necesite **reiniciar** el portátil ni **otro
> ordenador**. Puede usar `sudo` (siempre pidiéndote la contraseña en el momento)
> para cosas reversibles sin reinicio. Todo sobre tu máquina y tu propio proceso;
> solo Spectre V1.
>
> OpenCode: sigue `AGENTS.md` y la sección 2 de `ampliacion2.md` (permisos de
> `sudo`: contraseña que da el usuario, nunca guardada; restaurar siempre el estado
> del sistema). **No** edites GRUB, **no** reinicies, **no** toques las
> mitigaciones del kernel. No toques lo entregado ni las etiquetas `entrega-*`.

---

## 0. Qué se añade y qué NO

**Se hace (fases 21–30):** CI en GitHub, dashboard HTML, secreto binario en E2,
cuarta defensa (builtin de GCC), otros canales laterales, coste en energía,
ventana de especulación, efecto de SMT, asociatividad de caché, e informe tipo
paper + Docker.

**NO se hace aquí** (queda en `docs/ROADMAP.md`):
- **Mitigaciones del kernel ON vs OFF** → necesita reiniciar.
- **Tercera máquina (Intel u otra)** → necesita otro ordenador.

**Rama:** crea `ampliacion3` desde `main`. Un commit por fase, resultados en
`report/ampliacion/resultados.md`, bitácora en `report/ampliacion/BITACORA.md`,
checkpoints en `report/ampliacion/estado.txt` (fases 21–30), figuras en
`figures/ampliacion/` y derivados en `data/derived/ampliacion/` con sufijo `_fN`.
Actualiza el `DOSSIER.md` al final. `make test` pasa antes de cada commit; todo
código nuevo lleva su test.

---

## 1. Fases

### Fase 21 · CI en GitHub (autovalidación)
**Qué:** que el repositorio compile y pase los tests solo, en cada push.
**Qué hace OpenCode:** crea `.github/workflows/ci.yml` (GitHub Actions, Ubuntu) que
instale lo necesario y ejecute `make` y `make test`. Nada de medir ni `sudo`. Añade
al README el distintivo (badge) de estado. Comprueba que el YAML es válido.
**Salió bien si:** el flujo existe y es correcto; al hacer push, en GitHub sale el
tic verde de "passing" (eso lo ves tú en la web).

### Fase 22 · Dashboard HTML interactivo
**Qué:** una página única para enseñar toda la ampliación sin abrir el repo.
**Qué hace OpenCode:** genera `report/ampliacion/dashboard.html`, autocontenido, con
pestañas o secciones por bloque (caché, coste, ataque, perf, compilador…), las
figuras de `figures/ampliacion/` y las tablas clave de los CSV. Sin dependencias
externas de red (CSS/JS embebidos o desde cdnjs/jsdelivr si hace falta). Un script
`analysis/build_dashboard.py` que lo regenere a partir de los datos, con su test.
**Salió bien si:** el HTML abre en el navegador, muestra todo y se regenera con el
script.

### Fase 23 · Secreto binario en E2
**Qué saber:** comprobar si el hallazgo "el bit 7 nunca falla" era real o un efecto
del secreto en texto ASCII.
**Qué hace OpenCode:** añade al ataque E2 la opción de un secreto **aleatorio de
todos los bytes** (0–255), no solo texto (p. ej. una opción `--secret random` o
una semilla), con su test. Repite el ataque afinado (Fase 19) con el secreto
binario y compara el reparto de errores por bit: ¿sigue el bit 7 sin fallar o ahora
sí falla?
**Salió bien si:** tabla de errores por bit con secreto ASCII vs binario y
conclusión (artefacto del texto o propiedad real).

### Fase 24 · Cuarta defensa: builtin de GCC
**Qué saber:** cómo se compara `__builtin_speculation_safe_value` de GCC (defensa a
nivel de compilador, aquí `ssv`) con baseline, LFENCE, máscara y SLH.
**Nota:** el builtin existe en el GCC del repo (comprobado). Se añade una variante
`VARIANT_SSV` en `src/spectre.h` siguiendo el patrón de `VARIANT_LFENCE`/`MASK`,
con su test.
**Qué hace OpenCode:** mide el **coste** de `ssv` con el barrido de la Fase 1 (4 KiB
y 64 MiB) y su **eficacia** con el método de la Fase 4 (muchas repeticiones, IC95).
Añade `ssv` a las tablas comparativas junto a las otras defensas.
**Salió bien si:** `ssv` aparece en coste y eficacia, con una frase de dónde encaja.

### Fase 25 · Otros canales laterales
**Qué saber:** si el ataque funciona con técnicas distintas de Flush+Reload, y cómo
se comparan en velocidad y fiabilidad.
**Qué hace OpenCode:** implementa **Flush+Flush** y, si es viable,
**Prime+Probe** como canal de medida contra el **mismo gadget del propio proceso**
(nada de otros procesos). Mide la tasa de acierto y el ancho de banda de cada canal
en baseline, y comprueba que las defensas siguen dando 0 %. Scripts y tests nuevos.
**Salió bien si:** tabla "canal → tasa, ancho de banda, fiabilidad" y conclusión de
que el ataque no depende de una sola técnica.

### Fase 26 · Coste en energía (RAPL) — `sudo`, sin reinicio
**Qué saber:** cuántos julios cuesta cada defensa, no solo tiempo.
**Qué hace OpenCode:** detecta si hay contadores de energía en esta CPU
(`perf list | grep energy`, evento `power/energy-pkg/`, o
`/sys/class/powercap/`). Si los hay, mide el consumo de cada variante (baseline,
lfence, mask, slh, ssv) en condiciones de la Fase 14, con tu `sudo` si hace falta
bajar el candado de perf (y lo **restaura**). Calcula julios por iteración y
julios por byte recuperado.
**Si no hay RAPL en esta AMD:** lo documenta y salta (como se hizo con Clang). No
instala drivers del kernel.
**Salió bien si:** tabla "variante → energía por iteración" y conclusión "la
seguridad cuesta también X % más de energía", o nota de que no hay contadores.

### Fase 27 · Ventana de especulación
**Qué saber:** cuántas instrucciones alcanza a ejecutar el procesador de forma
transitoria antes de descubrir el fallo.
**Qué hace OpenCode:** crea un experimento que alarga el "gadget" transitorio paso a
paso (p. ej. metiendo N operaciones entre la comprobación y el acceso que filtra) y
mide hasta qué N el ataque sigue recuperando el secreto. Ese N marca el tamaño
aproximado de la ventana. Script, test y figura "tasa vs longitud del gadget".
**Salió bien si:** "la ventana especulativa alcanza ~N instrucciones" con su figura.

### Fase 28 · Efecto de SMT — `sudo`, sin reinicio
**Qué saber:** si el coste de las defensas cambia con el multihilo (SMT) activado o
desactivado.
**Qué hace OpenCode:** con tu `sudo`, desactiva SMT en caliente
(`echo off > /sys/devices/system/cpu/smt/control`), repite una sesión de E3 (y, si
procede, E1), y **restaura** SMT (`echo on`). Compara coste de LFENCE/máscara/etc.
con SMT on vs off. (Esto es en caliente, **no** reinicia.)
**Salió bien si:** tabla "SMT on vs off" para el coste y conclusión, con SMT
**restaurado a on** verificado en la bitácora.

### Fase 29 · Asociatividad de la caché
**Qué saber:** la asociatividad de L1/L2/L3 (la Fase 18 dejó la línea en 64 B pero
no la asociatividad).
**Qué hace OpenCode:** experimento de conjuntos de direcciones que compiten por la
misma vía (eviction sets): aumentar el número de direcciones separadas por el
tamaño de conjunto hasta que empiezan a expulsarse entre sí; ese número es la
asociatividad. Con perf si ayuda. Script, test y figura.
**Salió bien si:** "asociatividad estimada: L1 = X vías, L2 = Y, L3 = Z" o nota de
hasta dónde se pudo estimar.

### Fase 30 · Informe tipo paper (LaTeX) + cápsula Docker
**Qué:** empaquetar el estudio extendido como segundo entregable y hacerlo
reproducible.
**Qué hace OpenCode:**
- **Paper:** `report/ampliacion/paper/` con un LaTeX nuevo (plantilla de artículo,
  p. ej. IEEEtran o article) que convierta el DOSSIER en un documento con
  abstract, secciones, tablas y figuras, y lo compile a PDF. **No** toca la memoria
  entregada.
- **Docker:** un `Dockerfile` (y breve `docs/REPRODUCIR.md`) que monte el entorno y
  permita reejecutar los **análisis** (no las medidas de hardware) sobre los datos
  ya guardados. Si Docker no está instalado, escribe el Dockerfile y documenta que
  no pudo construirlo (no instala Docker sin permiso).
**Salió bien si:** `report/ampliacion/paper/paper.pdf` compila y el Dockerfile está
listo (construido o documentado).

---

## 2. Prompt maestro (lánzalo una vez)

Deja `ampliacion3.md` en la raíz del proyecto y pega esto en OpenCode cuando estés
cerca para dar la contraseña alguna vez:

```text
Lee AGENTS.md, docs/ampliacion.md, docs/ampliacion2.md y ampliacion3.md ENTEROS.
Las partes 1 y 2 (fases 0–20) ya están en main. Crea la rama ampliacion3 desde main
y mueve ampliacion3.md a docs/ampliacion3.md.

Vas a ejecutar las fases 21–30 de forma autónoma. Autorizaciones: puedes usar sudo
SOLO para lo que indica el documento (bajar el candado de perf, SMT en caliente,
energía), SOLO pidiéndome la contraseña en la terminal en el momento, nunca
guardándola en archivos, commits ni bitácora; restaura SIEMPRE el estado del sistema
al terminar cada fase. NO reinicies, NO edites GRUB, NO toques las mitigaciones del
kernel, NO midas en otra máquina. El portátil es ryzen5pro5675u, enchufado y sin
nada abierto; estoy cerca para la contraseña.

Trabaja en la rama ampliacion3, un commit por fase, con estado.txt y BITACORA.md
(fases 21–30). Datos en data/derived/ampliacion/ con sufijo _fN, figuras en
figures/ampliacion/, resultados en report/ampliacion/resultados.md; actualiza
report/ampliacion/DOSSIER.md al final. make test debe pasar antes de cada commit y
todo código nuevo lleva su test. No toques lo entregado (report/latex,
report/entrega, report/presentacion) ni las etiquetas entrega-*. El ataque E2 es
siempre contra el secreto del propio programa.

Orden: 21 (CI), 22 (dashboard), 23 (secreto binario), 24 (defensa ssv), 25 (otros
canales), 26 (energía RAPL), 27 (ventana de especulación), 28 (SMT), 29
(asociatividad), 30 (paper + Docker).

Si algo no está disponible (RAPL, Docker, un contador de perf), lo documentas y
sigues; no instalas nada salvo lo que el documento permita y con mi sudo. Si una
medida da algo imposible o make test falla y no lo arreglas, PARA y avísame en la
bitácora.

Al terminar, haz push de la rama ampliacion3 y escríbeme un resumen en palabras
sencillas: qué fases salieron, qué quedó pendiente, qué debo revisar, y si quieres
que fusione ampliacion3 en main como paso aparte.
```

Para ir fase a fase: «haz solo la Fase N de docs/ampliacion3.md de forma autónoma y
párate al terminar».

---

## 3. Tu parte: revisar

1. `report/ampliacion/BITACORA.md` y `resultados.md`: qué pasó y los números.
2. En GitHub: que la pestaña **Actions** salga en verde (Fase 21).
3. Abre `report/ampliacion/dashboard.html` (Fase 22) y
   `report/ampliacion/paper/paper.pdf` (Fase 30).
4. `make test` pasa; un commit por fase; etiquetas `entrega-*` intactas.
5. **Sistema restaurado:** perf (`cat /proc/sys/kernel/perf_event_paranoid`) y
   **SMT** (`cat /sys/devices/system/cpu/smt/control` debe decir `on`).
6. «Salió bien si…» de cada fase.

**Fusión:** igual que antes, la rama `ampliacion3` queda sin fusionar hasta que lo
decidas. Para unirla: «fusiona ampliacion3 en main con un commit de fusión, sin
mover las etiquetas entrega-*, y verifica que make test pasa y que las etiquetas no
se han movido».

### Lista de control (parte 3)

- [ ] Fase 21 · CI en GitHub
- [ ] Fase 22 · Dashboard HTML
- [ ] Fase 23 · Secreto binario en E2
- [ ] Fase 24 · Cuarta defensa (builtin de GCC)
- [ ] Fase 25 · Otros canales laterales (Flush+Flush / Prime+Probe)
- [ ] Fase 26 · Coste en energía (RAPL)
- [ ] Fase 27 · Ventana de especulación
- [ ] Fase 28 · Efecto de SMT
- [ ] Fase 29 · Asociatividad de la caché
- [ ] Fase 30 · Paper LaTeX + Docker
- [ ] **Sistema restaurado:** perf y SMT en estado normal
