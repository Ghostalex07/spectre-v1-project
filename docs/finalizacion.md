# Plan de finalización — dejar el repositorio limpio, completo y listo para ampliar

> Última fase del proyecto. No añade experimentos: **ordena, documenta y pule**
> todo lo que ya hay (la entrega y la ampliación partes 1 y 2) para que el
> repositorio quede profesional, fácil de entender y fácil de continuar.
>
> OpenCode: este es tu guion. Sigue `AGENTS.md`. Trabaja en la rama `ampliacion`.
> No borres datos de medidas ni toques lo entregado
> (`report/{latex,entrega,presentacion}`, etiquetas `entrega-*`). No hace falta
> `sudo` ni medir nada.

---

## 0. Objetivo

Que cualquiera que abra el repositorio dentro de seis meses (vosotros mismos, un
profesor, otro grupo) entienda en cinco minutos **qué es, qué se hizo, qué salió y
cómo seguir**. Para eso:

1. Un **README principal** que lo cuente todo y enlace al resto.
2. Un **dossier de resultados** único que reúna entrega + ampliación.
3. Los **docs ordenados** con un índice claro.
4. Una **hoja de ruta** de lo que queda por hacer.
5. El árbol **limpio**: sin archivos sueltos, nombres coherentes, todo compila y
   `make test` pasa.
6. Un **CHANGELOG** con la historia de versiones.
7. (Opcional, al final y con tu confirmación) **fusionar** la rama `ampliacion`
   en `main` para que todo viva en un solo sitio.

---

## 1. Qué significa "limpio y final" (lista de control)

- [ ] `README.md` actualizado (sección 2).
- [ ] `report/ampliacion/DOSSIER.md`: resultados de entrega + ampliación en un
      solo documento navegable (sección 3).
- [ ] `docs/README.md` como índice de toda la documentación, con una línea por
      archivo (sección 4).
- [ ] `docs/ROADMAP.md`: trabajo abierto y cómo abordarlo (sección 5).
- [ ] `CHANGELOG.md`: versiones de memoria, presentación y ampliación (sección 6).
- [ ] `PLAN.md` revisado: si está obsoleto, se archiva en `docs/historico/` o se
      actualiza; no se deja un plan viejo en la raíz confundiendo.
- [ ] Archivos sueltos de `report/` (borradores, `.md` de resultados antiguos)
      ordenados: los vigentes enlazados desde el dossier, los borradores a
      `report/historico/`.
- [ ] Nombres de figuras y CSV coherentes (ver sección 7); si se renombra algo,
      se actualizan las referencias.
- [ ] `.gitignore` cubre temporales (`bin/`, `*.aux`, `*.log`, `__pycache__`,
      PDFs de prueba fuera de `report/entrega`).
- [ ] Sin archivos en la raíz que no deban estar (nada de `memoria.tex`,
      `presentacion.html` ni sueltos de trabajo).
- [ ] `make` compila, `make test` pasa, `make memoria` y `make entrega`
      reproducen la memoria entregada byte a byte en texto.
- [ ] Etiquetas `entrega-memoria-v17` y `entrega-presentacion-v10` intactas.

---

## 2. README principal (lo más importante)

Reescribe `README.md` para que sea la puerta de entrada. Debe tener, en este orden:

1. **Título y una frase** de qué es el proyecto.
2. **Estado:** entregado (con la fecha y las etiquetas) + ampliación en curso.
3. **Los resultados en una tabla** (sacados de los datos, no inventados):
   - L3: Zen 2 9,6 ns vs Zen 3 11,3 ns (+17 %).
   - Coste E3 v2 a 64 MiB: LFENCE ~203 % mediana, máscara ~2,5 %, SLH ~7,6 %.
   - Ataque E2: baseline 100 % (8000/8000), defensas 0 %.
   - Frecuencia real 4,32 GHz, L1d = 4,0 ciclos (confirma el supuesto).
   - Línea de caché 64 B.
4. **Mapa del repositorio:** qué hay en `src/`, `scripts/`, `analysis/`, `data/`,
   `figures/`, `report/`, `docs/`, con una línea cada uno.
5. **Cómo reproducir:** los 4–5 comandos clave (`make`, `make test`,
   `make entrega`, cómo lanzar una campaña).
6. **Entrega vs ampliación:** qué carpetas/etiquetas son la entrega congelada y
   cuáles la ampliación.
7. **Cómo seguir ampliando:** enlace a `docs/ROADMAP.md` y a
   `docs/ampliacion.md` / `docs/ampliacion2.md`.
8. **Autores y asignatura.**

Tono: claro y directo, en español, sin jerga innecesaria. Usa tablas y enlaces
relativos a los archivos reales.

---

## 3. Dossier de resultados

Crea `report/ampliacion/DOSSIER.md`: un único documento que reúna **todos** los
resultados, de la entrega y de la ampliación, pensado para leerse de corrido.
Estructura sugerida:

- **Parte I — La entrega** (resumen de la memoria v17): E1 (caché), E3 (coste),
  E2 (modelo). Una página.
- **Parte II — Ampliación sin privilegios** (fases 1–11): E3 v2, frecuencia real,
  L3/TLB, E2 real, entrenamiento, compilador, mapa de caché, heatmaps, térmico.
- **Parte III — Ampliación con privilegios** (fases 12–20): SLH, perf (el porqué
  del coste), frecuencia fija, páginas grandes, línea de caché, E2 afinado,
  mitigaciones (solo ON).
- Cada sección: **qué se preguntó, qué salió (con la tabla/figura), qué
  concluimos.** Enlaza las figuras de `figures/ampliacion/` y las tablas de
  `data/derived/ampliacion/`.
- Reutiliza lo que ya está en `resultados.md` y `resumen.md`; el dossier es la
  versión navegable y bonita. Deja `resultados.md` y `BITACORA.md` como registro
  técnico.

No repitas números de memoria; toma cada cifra de su CSV para que no haya
contradicciones. Si algo contradice a la memoria, dilo explícitamente (p. ej. la
L3 con páginas grandes garantizadas llega a 16 MiB, no 32).

---

## 4. Índice de documentación

Reescribe `docs/README.md` como índice: una tabla «archivo → para qué sirve» con
todos los `.md` de `docs/`. Agrupa por temas: **entrega** (manual, machines,
thresholds, metrics, limitations, defense-guide, guia-estudio…), **ampliación**
(ampliacion, ampliacion2, ROADMAP), **proceso** (campaign, onboarding,
troubleshooting). Si dos docs se solapan mucho, nota cuál es el vigente.

---

## 5. Hoja de ruta

Crea `docs/ROADMAP.md` con el trabajo abierto, en orden de interés, cada punto con
una frase de **qué falta** y **cómo se haría**:

- **Mitigaciones del kernel ON vs OFF** (Fase 16 OFF): editar GRUB
  `mitigations=off`, reiniciar, repetir E2/E3, restaurar. Es el experimento grande
  que quedó a medias.
- **Asociatividad de la caché:** barrido de conjuntos; la Fase 18 dejó la línea
  (64 B) pero no la asociatividad.
- **Tercera máquina (Intel u otra):** el harness es portable; una máquina de otro
  fabricante daría una comparación más fuerte.
- **E2 entre procesos** (solo si se decide ampliar el alcance y con permiso
  explícito; hoy el proyecto se limita al propio proceso).
- **Informe extendido en LaTeX/PDF** a partir del dossier, si se quiere un
  segundo entregable.

Marca claramente cuáles necesitan `sudo` o reinicio.

---

## 6. CHANGELOG

Crea `CHANGELOG.md` con la historia, sacada de las etiquetas y commits:

- **Entrega** — memoria v1→v17 y presentación v1→v10 (una línea por hito
  importante: simplificación, referencias clicables, correcciones de cifras,
  columna "ejecución transitoria"…). Fecha de entrega.
- **Ampliación parte 1** (fases 0–11) — fecha, una línea por fase.
- **Ampliación parte 2** (fases 12–20) — fecha, una línea por fase.

Formato sencillo tipo "Keep a Changelog", en español.

---

## 7. Limpieza del árbol

- Mueve borradores y resultados antiguos de `report/` que ya no sean la fuente de
  verdad a `report/historico/` (no los borres: son trazabilidad). El dossier y la
  memoria entregada son la fuente vigente.
- Coherencia de nombres en `data/derived/ampliacion/` y `figures/ampliacion/`:
  todos con sufijo de fase (`_f13`, `_f14`…) como ya se hizo. Si alguno no lo
  tiene, renómbralo y actualiza las referencias en los `.md`.
- Revisa que `.gitignore` ignora `bin/`, objetos, PDFs de prueba, `__pycache__`,
  `*.aux/.log/.out` de LaTeX fuera de la entrega.
- Comprueba que no queda ningún archivo de trabajo en la raíz.
- `PLAN.md`: si describe el plan original ya cumplido, muévelo a
  `docs/historico/PLAN-original.md` y deja la raíz sin él, o actualízalo para que
  apunte al ROADMAP.

---

## 8. Verificación final (obligatoria antes del último commit)

- `make` → compila sin errores.
- `make test` → pasa (debe seguir dando los ~105 tests OK).
- `make entrega` → regenera y el **texto** de `report/entrega/memoria.pdf` sigue
  siendo idéntico al de la etiqueta `entrega-memoria-v17` (comparar con
  `pdftotext | tr -d '[:space:]'`). Si cambiara, algo se ha tocado que no debía:
  parar y avisar.
- Todas las etiquetas `entrega-*` apuntan a los mismos commits de antes.
- Todos los enlaces relativos del README y del dossier apuntan a archivos que
  existen (comprobar que no hay enlaces rotos).

---

## 9. (Opcional, al final) Fusionar en `main`

Por defecto **no** se hace sin tu visto bueno, porque cambia `main`. Si lo
autorizas, OpenCode fusiona `ampliacion` en `main` con un **commit de fusión** (sin
reescribir historia), de modo que:
- `main` pasa a tener el proyecto completo (entrega + ampliación);
- la entrega sigue reproducible exactamente por las etiquetas `entrega-*`, que no
  se mueven;
- el trabajo futuro sale de `main`.
Si prefieres dejar la entrega "pura" en `main`, no se fusiona y la rama
`ampliacion` queda como la versión completa; el README lo explica.

---

## 10. Prompt maestro de finalización

Deja `finalizacion.md` en la raíz del proyecto y pega esto en OpenCode:

```text
Lee AGENTS.md, docs/ampliacion.md, docs/ampliacion2.md y finalizacion.md ENTEROS.
Trabaja en la rama ampliacion (haz checkout; si no la tienes, tráela de origin).
Mueve finalizacion.md a docs/finalizacion.md.

Vas a FINALIZAR el repositorio siguiendo finalizacion.md. No midas nada, no uses
sudo, no toques lo entregado (report/latex, report/entrega, report/presentacion ni
las etiquetas entrega-*). No borres ningún CSV de medidas ni figura; lo que sea
histórico se mueve a carpetas historico/, no se elimina.

Haz, en este orden y con un commit por paso:
1. README.md principal según la sección 2 (con la tabla de resultados sacada de los
   CSV reales, no de memoria).
2. report/ampliacion/DOSSIER.md según la sección 3 (entrega + ampliación partes 1 y
   2, cada cifra tomada de su CSV; si algo contradice la memoria, dilo).
3. docs/README.md como índice (sección 4) y docs/ROADMAP.md (sección 5).
4. CHANGELOG.md (sección 6), a partir de las etiquetas y commits.
5. Limpieza del árbol (sección 7): historico/ para borradores, nombres coherentes,
   .gitignore, nada suelto en la raíz, PLAN.md reubicado o actualizado.
6. Verificación final (sección 8): make, make test, make entrega con el texto del
   PDF idéntico a la etiqueta entrega-memoria-v17, etiquetas intactas, enlaces del
   README y el dossier sin romper. Si algo falla, PARA y avísame.

NO fusiones con main (sección 9) salvo que yo te lo diga después; de momento déjalo
en la rama ampliacion y explícame en el README cuál es la rama completa.

Al terminar, haz push de la rama ampliacion y escríbeme un resumen en palabras
sencillas: qué archivos creaste o reorganizaste, el resultado de la verificación
final, y si quieres que fusione en main como paso aparte.
```

Si después quieres unificar todo en `main`, díselo con: «fusiona ampliacion en main
con un commit de fusión, sin mover las etiquetas entrega-*, y verifica que
make test pasa y que las etiquetas no se han movido».

---

## 11. Tu parte: revisar el resultado

Cuando termine:
1. Abre el `README.md` nuevo: ¿se entiende el proyecto de un vistazo?
2. Abre `report/ampliacion/DOSSIER.md`: ¿están todos los resultados y se leen bien?
3. Comprueba: `make test` pasa; `git tag` muestra `entrega-*` intactas;
   `git log --oneline` tiene un commit por paso; la raíz no tiene archivos sueltos.
4. Decide si quieres fusionar en `main` o dejar `ampliacion` como la rama completa.

Si quieres que alguien externo (Claude) le dé un repaso de redacción al README o al
dossier para que queden impecables, pídelo: «revisa la rama ampliacion y pule el
README y el DOSSIER».
