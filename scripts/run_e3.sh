#!/usr/bin/env bash
# E3: sobrecoste de las mitigaciones.
#
# Dos modos:
#   1) Barrido de sensibilidad (por defecto):
#        ./scripts/run_e3.sh <machine_id>
#        PROFILE=smoke ./scripts/run_e3.sh <machine_id>
#      Barre W, predictibilidad y tamaño de array, intercalando variantes por
#      bloques. Escribe e3_sweep_<machine_id>_<session>.csv.
#
#   2) Compatibilidad con la firma antigua (una variante y una configuración):
#        ./scripts/run_e3.sh <machine_id> <baseline|lfence|mask> [iterations] [reps] [out_dir]
#
# Variables del barrido: E3_WORK, E3_PREDICTABILITY, E3_ARRAY_BYTES,
# E3_ITERATIONS (o ITERATIONS), E3_BLOCKS, E3_REPS (o REPS), E3_WARMUP,
# E3_EVICT_BYTES, E3_SEED, SESSION_ID, PIN_CPU. PROFILE=default|session|smoke.
set -euo pipefail

source "$(dirname "$0")/common.sh"

MACHINE_ID="${1:-}"
[ -n "$MACHINE_ID" ] || die "uso: $0 <machine_id> [sweep|<baseline|lfence|mask>] [iterations] [reps] [out_dir]"
MODE="${2:-sweep}"

need_cmd make
make -C "$ROOT" all

case "$MODE" in
  baseline|lfence|mask)
    # Firma antigua: un binario por variante, sin barrido.
    ITERATIONS="${ITERATIONS:-${3:-10000000}}"
    REPS="${REPS:-${4:-30}}"
    OUT_DIR="${5:-$(machine_dir "$MACHINE_ID")}"
    ensure_machine_dir "$MACHINE_ID"
    OUT="$OUT_DIR/e3_${MACHINE_ID}_${MODE}.csv"
    STATE="$OUT_DIR/freq_${MACHINE_ID}_${SESSION_ID:-manual}.log"
    CPU="${PIN_CPU:-$(pick_cpu)}"

    echo "[E3] machine_id=$MACHINE_ID variant=$MODE iterations=$ITERATIONS reps=$REPS cpu=$CPU"
    record_state "$STATE" before "$CPU"
    PIN_CPU="$CPU" run_pinned "$ROOT/bin/e3_${MODE}" \
      --machine-id "$MACHINE_ID" \
      --iterations "$ITERATIONS" \
      --reps "$REPS" \
      --out "$OUT"
    record_state "$STATE" after "$CPU"
    echo "[E3] escrito $OUT"
    echo "[E3] estado: $STATE"
    ;;
  sweep)
    PROFILE="${PROFILE:-default}"
    case "$PROFILE" in
      default|session|smoke) ;;
      *) die "PROFILE no válido: $PROFILE (usa default, session o smoke)" ;;
    esac

    if [ "$PROFILE" = "smoke" ]; then
      WORK="${E3_WORK:-0,8}"
      PRED="${E3_PREDICTABILITY:-inrange,random_p50}"
      ARRAYS="${E3_ARRAY_BYTES:-4096,33554432}"
      ITER="${E3_ITERATIONS:-${ITERATIONS:-2000}}"
      BLOCKS="${E3_BLOCKS:-2}"
      REPS="${E3_REPS:-${REPS:-1}}"
      WARMUP="${E3_WARMUP:-64}"
    else
      WORK="${E3_WORK:-0,1,2,4,8,16,32,64}"
      PRED="${E3_PREDICTABILITY:-inrange,random_p1,random_p10,random_p50}"
      ARRAYS="${E3_ARRAY_BYTES:-4096,67108864}"
      ITER="${E3_ITERATIONS:-${ITERATIONS:-200000}}"
      BLOCKS="${E3_BLOCKS:-15}"
      if [ "$PROFILE" = "session" ]; then
        # Mismo barrido y 15 bloques, con dos repeticiones por bloque.
        REPS="${E3_REPS:-${REPS:-2}}"
      else
        REPS="${E3_REPS:-${REPS:-3}}"
      fi
      WARMUP="${E3_WARMUP:-256}"
    fi
    SEED="${E3_SEED:-20261124}"
    EVICT="${E3_EVICT_BYTES:-64M}"

    SESSION="${SESSION_ID:-manual}"
    export SESSION_ID="$SESSION"
    OUT_DIR="$(prepare_out_dir "$MACHINE_ID")"
    OUT="${OUT:-$OUT_DIR/e3_sweep_${MACHINE_ID}_${SESSION}.csv}"
    STATE="$OUT_DIR/freq_${MACHINE_ID}_${SESSION}.log"
    CPU="${PIN_CPU:-$(pick_cpu)}"

    E3_SLH="${E3_SLH:-0}"
    E3_SSV="${E3_SSV:-0}"
    if [ "$E3_SLH" = "1" ]; then
      make -C "$ROOT" bin/e3_sweep_slh
      E3_BIN="$ROOT/bin/e3_sweep_slh"
      OUT="${E3_OUT:-$OUT_DIR/e3_sweep_slh_${MACHINE_ID}_${SESSION}.csv}"
    elif [ "$E3_SSV" = "1" ]; then
      make -C "$ROOT" bin/e3_sweep_ssv
      E3_BIN="$ROOT/bin/e3_sweep_ssv"
      OUT="${E3_OUT:-$OUT_DIR/e3_sweep_ssv_${MACHINE_ID}_${SESSION}.csv}"
    else
      E3_BIN="$ROOT/bin/e3_sweep"
    fi
    echo "[E3 barrido] machine_id=$MACHINE_ID profile=$PROFILE session=$SESSION slh=$E3_SLH ssv=$E3_SSV"
    echo "[E3 barrido] W=$WORK pred=$PRED arrays=$ARRAYS iter=$ITER blocks=$BLOCKS reps=$REPS evict=$EVICT seed=$SEED cpu=$CPU"
    record_state "$STATE" before "$CPU"
    PIN_CPU="$CPU" run_pinned "$E3_BIN" \
      --machine-id "$MACHINE_ID" \
      --session-id "$SESSION" \
      --work "$WORK" \
      --predictability "$PRED" \
      --array-bytes "$ARRAYS" \
      --iterations "$ITER" \
      --blocks "$BLOCKS" \
      --reps "$REPS" \
      --warmup "$WARMUP" \
      --evict-bytes "$EVICT" \
      --seed "$SEED" \
      --out "$OUT"
    record_state "$STATE" after "$CPU"

    echo "[E3 barrido] escrito $OUT"
    echo "[E3 barrido] estado: $STATE"
    ;;
  *)
    die "modo no válido: $MODE (usa sweep, baseline, lfence o mask)"
    ;;
esac
