# Hoja de ruta

Trabajo abierto tras cerrar la ampliación (fases 0–30). Ordenado por interés; no forma parte de la entrega congelada.

## 1. Mitigaciones del kernel ON vs OFF (Fase 16 OFF)

**Qué falta.** La comparación ON/OFF de la Fase 16: solo se midió el estado ON. Falta el estado OFF para responder si las mitigaciones del kernel cambian la tasa de E2 o el coste de E3.

**Cómo se haría.** Con permiso explícito y `sudo`: hacer copia de `/etc/default/grub`, añadir `mitigations=off` a `GRUB_CMDLINE_LINUX_DEFAULT`, ejecutar `sudo update-grub` y reiniciar; comprobar que `/proc/cmdline` contiene el parámetro y que `/sys/devices/system/cpu/vulnerabilities/spectre_v1` muestra `Vulnerable`; repetir `collect_env.sh`, E2 baseline/LFENCE/máscara con umbral calibrado y E3 `PROFILE=session` en una sesión nueva; después quitar el parámetro, `sudo update-grub`, reiniciar y confirmar que `spectre_v1` vuelve a estar mitigado. No dejar el portátil con `mitigations=off`.

**Necesita:** `sudo` y **dos reinicios**. Es el experimento grande que quedó a medias.

## 2. Asociatividad de la caché — hecho

**Qué se preguntó.** La Fase 18 midió el tamaño de línea (64 B), pero no la asociatividad de L1d/L2/L3.

**Qué salió.** Medido en el `ryzen5pro5675u` con `src/e1_assoc.c` y `scripts/run_e1_assoc.sh`, y analizado con `analysis/plot_e1_assoc.py`. Datos: [`data/ryzen5pro5675u/20261222-145149-e1assoc/e1_assoc_ryzen5pro5675u.csv`](../data/ryzen5pro5675u/20261222-145149-e1assoc/e1_assoc_ryzen5pro5675u.csv); figura: [`figures/e1_assoc_ryzen5pro5675u.png`](../figures/e1_assoc_ryzen5pro5675u.png). Resultados: **L1d = 8 vías** (salto 8→9 de 2,2 a 6,5 ciclos TSC por acceso), **L2 = 8 vías** (salto 8→9 de 2,1 a 37,6 ciclos TSC) y **L3 no detectado** con el stride de 1 MiB (16 vías supuestas): no aparece salto en 17 y la mediana queda en 5–8 ciclos TSC pese a usar 32 MiB con páginas grandes, probablemente por un índice físico hasheado. Limitaciones en [`limitations.md`](limitations.md) §4.4: el método asume 8/8/16 vías para fijar los strides y necesita páginas grandes en L2/L3; no se generaliza a otras máquinas sin repetir la medida.

**Necesita:** solo la máquina local (sin `sudo`).

## 3. Tercera máquina (Intel u otra)

**Qué falta.** Una tercera microarquitectura para comparar con Zen 2 y Zen 3; la memoria ya cumple con dos–tres máquinas, pero Intel daría una comparación más fuerte y probaría la portabilidad del harness.

**Cómo se haría.** Clonar, ejecutar `collect_env.sh`, calibrar E1, `run_e1_hierarchy.sh`, y la campaña de [`campaign.md`](campaign.md) en una máquina del grupo; crear `data/<machine_id>/` y añadir la ficha en [`machines.md`](machines.md).

**Necesita:** otra máquina del grupo; no requiere `sudo` si ya hay compilador.

## 4. E2 entre procesos

**Qué falta.** Hoy E2 ataca siempre al secreto del propio programa. Un ataque entre procesos queda fuera del alcance actual.

**Cómo se haría.** Solo si el grupo decide ampliar el alcance y con permiso explícito: dos procesos cooperativos en el mismo equipo del grupo, uno con el secreto y otro que mide el canal, con las mismas garantías de seguridad y documentación. No atacar a terceros ni al kernel.

**Necesita:** decisión de alcance y, previsiblemente, permisos del sistema para compartir memoria o fijar CPU.

## 5. Informe extendido en LaTeX/PDF — hecho

**Estado.** Hecho en la rama `memoria-extendida`: informe técnico extenso en [`../report/memoria-extendida/memoria-extendida.pdf`](../report/memoria-extendida/memoria-extendida.pdf) y artículo corto en [`../report/ampliacion/paper/paper.pdf`](../report/ampliacion/paper/paper.pdf). Se mantienen como trabajo abierto los puntos 1–4.
