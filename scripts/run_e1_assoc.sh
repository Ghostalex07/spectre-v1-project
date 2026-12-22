#!/usr/bin/env bash
# E1 asociatividad: barrido de vías por conjunto en L1d, L2 y L3.
# Uso: ./scripts/run_e1_assoc.sh <machine_id> [out_dir]
# Variables: PROFILE=default|smoke, MAX_WAYS, HOPS, REPS, WARMUP,
#            SESSION_ID, PIN_CPU.
set -euo pipefail

source "$(dirname "$0")/common.sh"

MACHINE_ID="${1:-}"
[ -n "$MACHINE_ID" ] || die "uso: $0 <machine_id> [out_dir]"

PROFILE="${PROFILE:-default}"
case "$PROFILE" in
  default)
    MAX_WAYS="${MAX_WAYS:-32}"
    HOPS="${HOPS:-100000}"
    REPS="${REPS:-10}"
    WARMUP="${WARMUP:-10000}"
    ;;
  smoke)
    MAX_WAYS="${MAX_WAYS:-12}"
    HOPS="${HOPS:-2000}"
    REPS="${REPS:-2}"
    WARMUP="${WARMUP:-100}"
    ;;
  *)
    die "PROFILE no válido: $PROFILE (usa default o smoke)"
    ;;
esac

if [ -n "${2:-}" ]; then
  OUT_DIR="$2"
elif [ -n "${SESSION_ID:-}" ]; then
  OUT_DIR="$(data_out_dir "$MACHINE_ID")"
else
  OUT_DIR="$(machine_dir "$MACHINE_ID")"
fi
mkdir -p "$OUT_DIR"
OUT="$OUT_DIR/e1_assoc_${MACHINE_ID}.csv"
STATE="$OUT_DIR/freq_${MACHINE_ID}_${SESSION_ID:-manual}.log"
CPU="${PIN_CPU:-$(pick_cpu)}"

need_cmd make
make -C "$ROOT" all

ARGS=(--machine-id "$MACHINE_ID" --level all --max-ways "$MAX_WAYS"
      --hops "$HOPS" --reps "$REPS" --warmup "$WARMUP" --out "$OUT")
if [ -n "${SESSION_ID:-}" ]; then
  ARGS+=(--session-id "$SESSION_ID")
fi

echo "[E1-asociatividad] machine_id=$MACHINE_ID session=${SESSION_ID:-manual} profile=$PROFILE max_ways=$MAX_WAYS hops=$HOPS reps=$REPS warmup=$WARMUP cpu=$CPU"
record_state "$STATE" before "$CPU"
PIN_CPU="$CPU" run_pinned "$ROOT/bin/e1_assoc" "${ARGS[@]}"
record_state "$STATE" after "$CPU"
echo "[E1-asociatividad] escrito $OUT"
echo "[E1-asociatividad] estado: $STATE"
