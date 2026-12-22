#!/usr/bin/env bash
# Reejecuta análisis sobre los datos guardados (no mide hardware).
set -euo pipefail
cd "$(dirname "$0")/.."
make validate
python3 analysis/build_dashboard.py
for phase in phase24 phase25 phase26 phase27 phase28 phase29; do
  echo "== analysis/ampliacion.py $phase"
  python3 analysis/ampliacion.py "$phase"
done
echo "Análisis regenerados sobre los datos guardados."
