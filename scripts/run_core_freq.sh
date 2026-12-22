#!/usr/bin/env bash
# Frecuencia del núcleo con una cadena de sumas dependientes (rdtscp).
# Uso: ./scripts/run_core_freq.sh <machine_id> [before|after] [reps] [adds]
# Variables: SESSION_ID, PIN_CPU, ADDS, REPS, WARMUP_ADDS, TSC_MHZ.
set -euo pipefail

source "$(dirname "$0")/common.sh"

MACHINE_ID="${1:-}"
[ -n "$MACHINE_ID" ] || die "uso: $0 <machine_id> [before|after] [reps] [adds]"
PHASE="${2:-before}"
REPS="${3:-${REPS:-10}}"
ADDS="${4:-${ADDS:-200000000}}"
WARMUP_ADDS="${WARMUP_ADDS:-20000000}"

case "$PHASE" in
  before|after) ;;
  *) die "fase no válida: $PHASE (usa before o after)" ;;
esac

if [ -n "${SESSION_ID:-}" ]; then
  OUT_DIR="$(data_out_dir "$MACHINE_ID")"
else
  OUT_DIR="$(machine_dir "$MACHINE_ID")"
fi
mkdir -p "$OUT_DIR"
OUT="$OUT_DIR/core_freq_${MACHINE_ID}_${PHASE}${FREQ_TAG:+_$FREQ_TAG}.csv"

need_cmd make
make -C "$ROOT" bin/core_freq

CPU="${PIN_CPU:-$(pick_cpu)}"
ARGS=(
  --machine-id "$MACHINE_ID"
  --phase "$PHASE"
  --reps "$REPS"
  --adds "$ADDS"
  --warmup-adds "$WARMUP_ADDS"
  --out "$OUT"
)
if [ -n "${SESSION_ID:-}" ]; then
  ARGS+=(--session-id "$SESSION_ID")
fi
if [ -n "${TSC_MHZ:-}" ]; then
  ARGS+=(--tsc-mhz "$TSC_MHZ")
fi

echo "[core_freq] machine_id=$MACHINE_ID phase=$PHASE reps=$REPS adds=$ADDS cpu=$CPU"
PIN_CPU="$CPU" run_pinned "$ROOT/bin/core_freq" "${ARGS[@]}"
echo "[core_freq] escrito $OUT"
