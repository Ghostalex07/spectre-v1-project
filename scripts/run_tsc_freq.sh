#!/usr/bin/env bash
# Estima la frecuencia del TSC (MHz) con rdtsc y CLOCK_MONOTONIC_RAW.
# Uso: ./scripts/run_tsc_freq.sh <machine_id> [reps] [interval_ms] [out_dir]
set -euo pipefail

source "$(dirname "$0")/common.sh"

MACHINE_ID="${1:-}"
[ -n "$MACHINE_ID" ] || die "uso: $0 <machine_id> [reps] [interval_ms] [out_dir]"

REPS="${2:-20}"
INTERVAL_MS="${3:-1000}"
if [ -n "${4:-}" ]; then
  OUT_DIR="$4"
elif [ -n "${SESSION_ID:-}" ]; then
  OUT_DIR="$(data_out_dir "$MACHINE_ID")"
else
  OUT_DIR="$(machine_dir "$MACHINE_ID")"
fi
mkdir -p "$OUT_DIR"
OUT="$OUT_DIR/tsc_freq_${MACHINE_ID}.csv"

need_cmd make
make -C "$ROOT" bin/tsc_freq

echo "[tsc] machine_id=$MACHINE_ID reps=$REPS interval=${INTERVAL_MS}ms"
PIN_CPU="${PIN_CPU:-$(pick_cpu)}" run_pinned "$ROOT/bin/tsc_freq" \
  --machine-id "$MACHINE_ID" \
  --reps "$REPS" \
  --interval-ms "$INTERVAL_MS" \
  --out "$OUT"

echo "[tsc] escrito $OUT"
