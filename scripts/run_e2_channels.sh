#!/usr/bin/env bash
# Medición de canales laterales: Flush+Reload o Flush+Flush.
# Uso: CHANNEL=flushflush THRESHOLD=180 ./scripts/run_e2_channels.sh <machine> <baseline|lfence|mask> ...
# Reutiliza run_e2.sh; la etiqueta de salida es E2_TAG (por defecto el canal).
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CHANNEL="${CHANNEL:-flushflush}"
E2_TAG="${E2_TAG:-$CHANNEL}"
export CHANNEL E2_TAG
exec "$ROOT/scripts/run_e2.sh" "$@"
