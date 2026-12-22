#!/usr/bin/env bash
# Script maestro reproducible de la ampliación (fases 0 a 11).
# Reanudable: cada fase terminada se anota en report/ampliacion/estado.txt.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
MACHINE=ryzen5pro5675u
REP="$ROOT/report/ampliacion"
ESTADO="$REP/estado.txt"
BITACORA="$REP/BITACORA.md"
DER="$ROOT/data/derived/ampliacion"
FIG="$ROOT/figures/ampliacion"
LOGDIR="/tmp/opencode"
mkdir -p "$REP" "$DER" "$FIG" "$LOGDIR" "$ROOT/data/$MACHINE"

touch "$ESTADO"
if [ ! -f "$BITACORA" ]; then
  printf '# Bitácora de la ampliación\n\n' > "$BITACORA"
fi

log() {
  local msg="$*"
  printf '%s %s\n' "$(date -Is)" "$msg" | tee -a "$BITACORA"
}

on_error() {
  local rc=$? line=$1 cmd=$2
  log "ERROR (rc=$rc, línea=$line): $cmd — master detenido; revisar BITACORA/resultados"
  exit "$rc"
}
trap 'on_error $LINENO "$BASH_COMMAND"' ERR

phase_done() { grep -q "^fase $1 estado=ok" "$ESTADO"; }
mark_done() { echo "fase $1 estado=ok $(date -Is) $2" >> "$ESTADO"; log "fase $1 OK: $2"; }

run_logged() {
  local desc="$1"; shift
  log "INICIO $desc :: $*"
  "$@" >>"$LOGDIR/ampliacion-$(date -u +%Y%m%d).log" 2>&1
  log "OK $desc"
}

snapshot_freq() {
  local label="$1"
  SESSION_ID=ampliacion-thermal FREQ_TAG="${label}_$(date -u +%H%M%S)" \
    ./scripts/run_core_freq.sh "$MACHINE" before >>"$LOGDIR/ampliacion-$(date -u +%Y%m%d).log" 2>&1 || \
    log "aviso: falló snapshot de frecuencia $label"
  log "snapshot frecuencia $label"
}

ensure_env() {
  local sid="$1"
  if [ ! -f "data/$MACHINE/$sid/env_${MACHINE}.txt" ]; then
    SESSION_ID="$sid" ./scripts/collect_env.sh "$MACHINE" >>"$LOGDIR/ampliacion-$(date -u +%Y%m%d).log" 2>&1
    log "entorno recogido para $sid" >&2
  fi
}

new_session() {
  local label="$1"
  local ts
  ts="$(date -u +%Y%m%d-%H%M%S)"
  local sid="${ts}-${label}"
  while [ -e "data/$MACHINE/$sid" ]; do
    sid="${ts}-${label}-$RANDOM"
  done
  echo "$sid"
}

session_file() {
  local n="$1"
  local f="$REP/sesion_fase${n}.txt"
  if [ ! -s "$f" ]; then
    local sid
    sid="$(new_session "f${n}")"
    echo "$sid" > "$f"
    ensure_env "$sid"
  fi
  head -n1 "$f"
}

check_gate() {
  log "gate: make test"
  make test >>"$LOGDIR/ampliacion-test.log" 2>&1 || { log "PARADA: make test falla"; return 1; }
  log "gate: make validate"
  make validate >>"$LOGDIR/ampliacion-validate.log" 2>&1 || { log "PARADA: make validate falla"; return 1; }
  log "gate OK"
}

commit_phase() {
  local n="$1" msg="$2"; shift 2
  check_gate
  git add "$@"
  if git diff --cached --quiet; then
    log "fase $n: sin cambios nuevos que commitear"
  else
    git commit -m "ampliacion: fase $n — $msg" >>"$LOGDIR/ampliacion-git.log" 2>&1
    log "commit fase $n"
  fi
  git push -u origin ampliacion >>"$LOGDIR/ampliacion-git.log" 2>&1 || log "aviso: push fase $n falló"
  mark_done "$n" "$msg"
}

verify_tags() {
  git tag -l 'entrega-*' --format='%(refname:short) %(objectname)' > "$REP/etiquetas_entrega_actual.txt"
  if ! diff -q "$REP/etiquetas_entrega_inicial.txt" "$REP/etiquetas_entrega_actual.txt" >/dev/null; then
    log "PARADA: las etiquetas entrega-* han cambiado"
    exit 2
  fi
}

append_runtime() {
  local phase="$1" variant="$2" train="$3" threshold="$4" tag="$5" runs="$6" bytes="$7" elapsed="$8"
  local f="$REP/e2_runtime.csv"
  if [ ! -f "$f" ]; then
    echo "phase,variant,train,threshold,tag,runs,bytes,elapsed_s" > "$f"
  fi
  echo "$phase,$variant,$train,$threshold,$tag,$runs,$bytes,$elapsed" >> "$f"
}

timed() {
  local start end
  start="$(date +%s.%N)"
  "$@" >>"$LOGDIR/ampliacion-$(date -u +%Y%m%d).log" 2>&1
  end="$(date +%s.%N)"
  awk -v a="$start" -v b="$end" 'BEGIN { printf "%.3f", b-a }'
}

# ---------------------------------------------------------------- fase 0
if ! phase_done 0; then
  log "fase 0: preparación"
  [ "$(git rev-parse --abbrev-ref HEAD)" = "ampliacion" ] || { log "PARADA: rama actual no es ampliacion"; exit 2; }
  git tag -l 'entrega-*' --format='%(refname:short) %(objectname)' > "$REP/etiquetas_entrega_inicial.txt"
  [ -f "$REP/resultados.md" ] || printf '# Resultados de la ampliación\n' > "$REP/resultados.md"
  [ -f "$ESTADO" ] || : > "$ESTADO"
  mkdir -p "$DER" "$FIG"
  touch "$DER/.gitkeep" "$FIG/.gitkeep"
  ensure_env ampliacion-thermal
  snapshot_freq fase0
  log "fase 0: make y make test iniciales"
  make >>"$LOGDIR/ampliacion-make.log" 2>&1
  make test >>"$LOGDIR/ampliacion-test.log" 2>&1
  verify_tags
  verify_tags >/dev/null 2>&1 || true
  commit_phase 0 "preparación, guion maestro y aviso en AGENTS" \
    AGENTS.md docs/ampliacion.md report/ampliacion scripts/run_ampliacion.sh \
    analysis/ampliacion.py tests/test_ampliacion.py scripts/run_e2.sh \
    scripts/run_core_freq.sh src/e2_spectre.c data/derived/ampliacion \
    figures/ampliacion "data/$MACHINE/ampliacion-thermal"
  verify_tags
fi

# ---------------------------------------------------------------- fase 1
if ! phase_done 1; then
  log "fase 1: E3 v2 (3 sesiones)"
  touch "$REP/sesiones_fase1.txt"
  valid_sessions() {
    local count=0
    while IFS= read -r sid; do
      [ -n "$sid" ] || continue
      local f="data/$MACHINE/$sid/e3_sweep_${MACHINE}_${sid}.csv"
      if [ -f "$f" ] && [ "$(wc -l < "$f")" -eq 5761 ] && head -1 "$f" | grep -q design_version; then
        count=$((count + 1))
      fi
    done < "$REP/sesiones_fase1.txt"
    echo "$count"
  }
  attempts=0
  while [ "$(valid_sessions)" -lt 3 ]; do
    attempts=$((attempts + 1))
    [ "$attempts" -le 9 ] || { log "PARADA: no se consiguen 3 sesiones v2 válidas"; exit 1; }
    sid="$(new_session e3v2)"
    echo "$sid" >> "$REP/sesiones_fase1.txt"
    ensure_env "$sid"
    snapshot_freq "f1_${sid}_before"
    PROFILE=session SESSION_ID="$sid" ./scripts/run_e3.sh "$MACHINE" >>"$LOGDIR/ampliacion-$(date -u +%Y%m%d).log" 2>&1
    snapshot_freq "f1_${sid}_after"
    f="data/$MACHINE/$sid/e3_sweep_${MACHINE}_${sid}.csv"
    if [ ! -f "$f" ] || [ "$(wc -l < "$f")" -ne 5761 ] || ! head -1 "$f" | grep -q design_version; then
      log "sesión E3 inválida o incompleta: $sid; se aparta a /tmp/opencode"
      mv "data/$MACHINE/$sid" "/tmp/opencode/sesion_invalida_${sid}_$(date -u +%H%M%S)"
    else
      log "sesión E3 v2 válida: $sid"
    fi
  done
  run_logged "análisis fase 1" python3 analysis/ampliacion.py phase1
  session_dirs=()
  while IFS= read -r sid; do
    [ -n "$sid" ] || continue
    [ -d "data/$MACHINE/$sid" ] && session_dirs+=("data/$MACHINE/$sid")
  done < "$REP/sesiones_fase1.txt"
  commit_phase 1 "E3 v2 en tres sesiones, comparativa con v1" \
    report/ampliacion data/derived/ampliacion figures/ampliacion \
    "data/$MACHINE/ampliacion-thermal" "${session_dirs[@]}"
  verify_tags
fi

# ---------------------------------------------------------------- fase 2
if ! phase_done 2; then
  log "fase 2: frecuencia real del núcleo"
  sid="$(session_file 2)"
  ensure_env "$sid"
  snapshot_freq "f2_${sid}_before"
  SESSION_ID="$sid" ./scripts/run_core_freq.sh "$MACHINE" before >>"$LOGDIR/ampliacion-$(date -u +%Y%m%d).log" 2>&1
  SESSION_ID="$sid" ./scripts/run_e1_hierarchy.sh "$MACHINE" >>"$LOGDIR/ampliacion-$(date -u +%Y%m%d).log" 2>&1
  SESSION_ID="$sid" ./scripts/run_core_freq.sh "$MACHINE" after >>"$LOGDIR/ampliacion-$(date -u +%Y%m%d).log" 2>&1
  SESSION_ID="$sid" ./scripts/run_tsc_freq.sh "$MACHINE" 5 200 >>"$LOGDIR/ampliacion-$(date -u +%Y%m%d).log" 2>&1
  snapshot_freq "f2_${sid}_end"
  run_logged "análisis fase 2" python3 analysis/ampliacion.py phase2
  commit_phase 2 "frecuencia real del núcleo y recálculo de L1d" \
    report/ampliacion data/derived/ampliacion figures/ampliacion "data/$MACHINE/$sid" "data/$MACHINE/ampliacion-thermal"
fi

# ---------------------------------------------------------------- fase 3
if ! phase_done 3; then
  log "fase 3: L3 frente a TLB con páginas grandes"
  sid="$(session_file 3)"
  ensure_env "$sid"
  snapshot_freq "f3_${sid}_before"
  SESSION_ID="$sid" ./scripts/run_tsc_freq.sh "$MACHINE" 5 200 >>"$LOGDIR/ampliacion-$(date -u +%Y%m%d).log" 2>&1
  SESSION_ID="$sid" ./scripts/run_e1_hierarchy.sh "$MACHINE" >>"$LOGDIR/ampliacion-$(date -u +%Y%m%d).log" 2>&1
  HUGEPAGE=1 SESSION_ID="$sid" ./scripts/run_e1_hierarchy.sh "$MACHINE" >>"$LOGDIR/ampliacion-$(date -u +%Y%m%d).log" 2>&1
  snapshot_freq "f3_${sid}_after"
  run_logged "análisis fase 3" python3 analysis/ampliacion.py phase3
  commit_phase 3 "L3 frente a TLB con páginas grandes" \
    report/ampliacion data/derived/ampliacion figures/ampliacion "data/$MACHINE/$sid" "data/$MACHINE/ampliacion-thermal"
fi

# ---------------------------------------------------------------- fase 4
if ! phase_done 4; then
  log "fase 4: E2 real, tasa y ancho de banda"
  sid="$(session_file 4)"
  ensure_env "$sid"
  snapshot_freq "f4_${sid}_before"
  SESSION_ID="$sid" ./scripts/run_tsc_freq.sh "$MACHINE" 5 200 >>"$LOGDIR/ampliacion-$(date -u +%Y%m%d).log" 2>&1
  SESSION_ID="$sid" ./scripts/run_e1.sh "$MACHINE" 10000 64 >>"$LOGDIR/ampliacion-$(date -u +%Y%m%d).log" 2>&1
  T="$(python3 analysis/ampliacion.py phase4-threshold)"
  log "umbral calibrado fase 4: T=$T"
  for variant in baseline lfence mask; do
    snapshot_freq "f4_${variant}_before"
    elapsed="$(SESSION_ID="$sid" E2_TAG=f4 RUNS=200 THRESHOLD="$T" timed ./scripts/run_e2.sh "$MACHINE" "$variant")"
    append_runtime f4 "$variant" 5 "$T" f4 200 40 "$elapsed"
    log "E2 fase4 $variant T=$T elapsed=${elapsed}s"
    snapshot_freq "f4_${variant}_after"
  done
  run_logged "análisis fase 4" python3 analysis/ampliacion.py phase4
  commit_phase 4 "E2 real: tasas, IC95 y ancho de banda" \
    report/ampliacion data/derived/ampliacion figures/ampliacion "data/$MACHINE/$sid" "data/$MACHINE/ampliacion-thermal"
fi

# ---------------------------------------------------------------- fase 5
if ! phase_done 5; then
  log "fase 5: E2 según entrenamiento y umbral"
  sid="$(session_file 4)"
  T="$(awk -F, 'NR==2{print $NF}' "$DER/f4_threshold.csv" | tr -d '\r')"
  for t in 1 2 3 5 8 16 32; do
    snapshot_freq "f5_train${t}_before"
    elapsed="$(SESSION_ID="$sid" E2_TAG="train${t}" TRAIN="$t" RUNS=100 THRESHOLD="$T" timed ./scripts/run_e2.sh "$MACHINE" baseline)"
    append_runtime f5 baseline "$t" "$T" "train${t}" 100 40 "$elapsed"
    log "E2 fase5 train=$t T=$T elapsed=${elapsed}s"
    snapshot_freq "f5_train${t}_after"
  done
  run_logged "análisis fase 5" python3 analysis/ampliacion.py phase5
  commit_phase 5 "E2: barrido de entrenamientos y modelo de umbral" \
    report/ampliacion data/derived/ampliacion figures/ampliacion "data/$MACHINE/$sid" "data/$MACHINE/ampliacion-thermal"
fi

# ---------------------------------------------------------------- fase 6
if ! phase_done 6; then
  log "fase 6: SLH con Clang"
  if command -v clang >/dev/null 2>&1; then
    log "aviso: clang presente pero la variante SLH no está implementada en el harness; se documenta"
  else
    log "Clang no disponible: se salta SLH"
  fi
  run_logged "análisis fase 6" python3 analysis/ampliacion.py phase6
  commit_phase 6 "SLH/Clang: disponibilidad documentada" report/ampliacion
fi

# ---------------------------------------------------------------- fase 7
if ! phase_done 7; then
  log "fase 7: estudio de compilador"
  sid="$(session_file 7)"
  ensure_env "$sid"
  snapshot_freq "f7_${sid}_before"
  mkdir -p "$ROOT/bin"
  for opt in O0 O2 O3; do
    flags="-$opt -std=c11 -Wall -Wextra -Wno-unused-parameter -fno-if-conversion -fno-if-conversion2"
    gcc $flags -DCOMPILE_FLAGS="\"$flags\"" -o "bin/amp_e3_sweep_$opt" src/e3_sweep.c
    objdump -d -Mintel "bin/amp_e3_sweep_$opt" > "$DER/asm_e3_sweep_gcc_${opt}_f7.txt"
    bin/amp_e3_sweep_$opt --machine-id "$MACHINE" --session-id "$sid" \
      --work 0,8 --predictability inrange,random_p50 --array-bytes 4096,67108864 \
      --iterations 50000 --blocks 5 --reps 2 --warmup 256 --evict-bytes 64M \
      --seed 20261124 --out "data/$MACHINE/$sid/e3_compiler_gcc_$opt.csv" \
      >>"$LOGDIR/ampliacion-$(date -u +%Y%m%d).log" 2>&1
    log "compilado y medido E3 gcc -$opt"
  done
  snapshot_freq "f7_${sid}_after"
  run_logged "análisis fase 7" python3 analysis/ampliacion.py phase7
  commit_phase 7 "estudio de compilador gcc -O0/-O2/-O3" \
    report/ampliacion data/derived/ampliacion figures/ampliacion "data/$MACHINE/$sid" "data/$MACHINE/ampliacion-thermal"
fi

# ---------------------------------------------------------------- fase 8
if ! phase_done 8; then
  log "fase 8: mapa fino de caché"
  sid="$(session_file 8)"
  ensure_env "$sid"
  snapshot_freq "f8_${sid}_before"
  SESSION_ID="$sid" ./scripts/run_tsc_freq.sh "$MACHINE" 5 200 >>"$LOGDIR/ampliacion-$(date -u +%Y%m%d).log" 2>&1
  SIZES="4096,8192,12288,16384,20480,24576,28672,32768,40960,49152,57344,65536,98304,131072,196608,262144,327680,393216,458752,524288,655360,786432,1048576,1572864,2097152,3145728,4194304,6291456,8388608,10485760,12582912,14680064,16777216,20971520,25165824,33554432,50331648,67108864,100663296,134217728,201326592,268435456" \
  SESSION_ID="$sid" SIZES="$SIZES" HOPS=400000 REPS=15 ./scripts/run_e1_hierarchy.sh "$MACHINE" >>"$LOGDIR/ampliacion-$(date -u +%Y%m%d).log" 2>&1
  snapshot_freq "f8_${sid}_after"
  run_logged "análisis fase 8" python3 analysis/ampliacion.py phase8
  commit_phase 8 "mapa fino de caché y detección de saltos" \
    report/ampliacion data/derived/ampliacion figures/ampliacion "data/$MACHINE/$sid" "data/$MACHINE/ampliacion-thermal"
fi

# ---------------------------------------------------------------- fase 9
if ! phase_done 9; then
  log "fase 9: heatmaps 2D de coste"
  run_logged "análisis fase 9" python3 analysis/ampliacion.py phase9
  commit_phase 9 "heatmaps 2D de coste E3 v2" report/ampliacion data/derived/ampliacion figures/ampliacion
fi

# ---------------------------------------------------------------- fase 10
if ! phase_done 10; then
  log "fase 10: térmico"
  snapshot_freq "f10_end"
  run_logged "análisis fase 10" python3 analysis/ampliacion.py phase10
  commit_phase 10 "frecuencia durante la campaña y variación térmica" \
    report/ampliacion data/derived/ampliacion figures/ampliacion "data/$MACHINE/ampliacion-thermal"
fi

# ---------------------------------------------------------------- fase 11
if ! phase_done 11; then
  log "fase 11: informe extendido"
  run_logged "análisis fase 11" python3 analysis/ampliacion.py phase11
  commit_phase 11 "informe extendido de la ampliación" \
    report/ampliacion data/derived/ampliacion figures/ampliacion
fi

verify_tags
log "AMPLIACIÓN COMPLETADA: fases 0 a 11"
git add report/ampliacion data/derived/ampliacion figures/ampliacion
if ! git diff --cached --quiet; then
  git commit -m "ampliacion: cierre de estado y bitacora" >>"$LOGDIR/ampliacion-git.log" 2>&1 || true
fi
git push -u origin ampliacion >>"$LOGDIR/ampliacion-git.log" 2>&1 || log "aviso: push final falló"
