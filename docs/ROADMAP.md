# Hoja de ruta

Trabajo abierto tras cerrar la ampliación (fases 0–20). Ordenado por interés; no forma parte de la entrega congelada.

## 1. Mitigaciones del kernel ON vs OFF (Fase 16 OFF)

**Qué falta.** La comparación ON/OFF de la Fase 16: solo se midió el estado ON. Falta el estado OFF para responder si las mitigaciones del kernel cambian la tasa de E2 o el coste de E3.

**Cómo se haría.** Con permiso explícito y `sudo`: hacer copia de `/etc/default/grub`, añadir `mitigations=off` a `GRUB_CMDLINE_LINUX_DEFAULT`, ejecutar `sudo update-grub` y reiniciar; comprobar que `/proc/cmdline` contiene el parámetro y que `/sys/devices/system/cpu/vulnerabilities/spectre_v1` muestra `Vulnerable`; repetir `collect_env.sh`, E2 baseline/LFENCE/máscara con umbral calibrado y E3 `PROFILE=session` en una sesión nueva; después quitar el parámetro, `sudo update-grub`, reiniciar y confirmar que `spectre_v1` vuelve a estar mitigado. No dejar el portátil con `mitigations=off`.

**Necesita:** `sudo` y **dos reinicios**. Es el experimento grande que quedó a medias.

## 2. Asociatividad de la caché

**Qué falta.** La Fase 18 midió el tamaño de línea (64 B), pero no la asociatividad de L1d/L2/L3.

**Cómo se haría.** Un test de conjuntos con un array de `N` páginas o líneas que colisionen en el mismo conjunto (misma dirección módulo `vías × línea × conjuntos`) y un barrido de 1 a 32 vías por conjunto; el número de vías se detecta donde la latencia salta al reutilizar el mismo conjunto. Añadirlo como modo de `src/e1_stride.c` o un binario nuevo con test en `tests/`.

**Necesita:** solo la máquina local (sin `sudo`).

## 3. Tercera máquina (Intel u otra)

**Qué falta.** Una tercera microarquitectura para comparar con Zen 2 y Zen 3; la memoria ya cumple con dos–tres máquinas, pero Intel daría una comparación más fuerte y probaría la portabilidad del harness.

**Cómo se haría.** Clonar, ejecutar `collect_env.sh`, calibrar E1, `run_e1_hierarchy.sh`, y la campaña de [`campaign.md`](campaign.md) en una máquina del grupo; crear `data/<machine_id>/` y añadir la ficha en [`machines.md`](machines.md).

**Necesita:** otra máquina del grupo; no requiere `sudo` si ya hay compilador.

## 4. E2 entre procesos

**Qué falta.** Hoy E2 ataca siempre al secreto del propio programa. Un ataque entre procesos queda fuera del alcance actual.

**Cómo se haría.** Solo si el grupo decide ampliar el alcance y con permiso explícito: dos procesos cooperativos en el mismo equipo del grupo, uno con el secreto y otro que mide el canal, con las mismas garantías de seguridad y documentación. No atacar a terceros ni al kernel.

**Necesita:** decisión de alcance y, previsiblemente, permisos del sistema para compartir memoria o fijar CPU.

## 5. Informe extendido en LaTeX/PDF

**Qué falta.** El informe extendido está en Markdown (`report/ampliacion/resumen.md` y `DOSSIER.md`). Si se quiere un segundo entregable formal, faltaría su versión LaTeX/PDF.

**Cómo se haría.** Convertir `DOSSIER.md` o `resumen.md` a una plantilla LaTeX propia en `report/ampliacion/` (sin tocar `report/latex/` de la entrega), reutilizando figuras de `figures/ampliacion/` y las tablas de `data/derived/ampliacion/`.

**Necesita:** solo edición y LaTeX local.
