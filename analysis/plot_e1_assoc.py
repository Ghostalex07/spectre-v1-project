#!/usr/bin/env python3
"""Figura y detección de asociatividad de caché (E1 asociatividad).

Lee un CSV de e1_assoc y representa cycles_per_load frente al número de
direcciones del conjunto de conflicto (ways), por nivel L1/L2/L3. La
asociatividad se detecta por el primer salto significativo de la mediana:
median(k+1) >= ratio * median(k) y median(k+1) - median(k) >= min_delta.
"""
from __future__ import annotations

import argparse
import math
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    DATA_DIR, FIGURES_DIR, find_data_file, median, p5, p95,
    read_rows, require_matplotlib, to_float,
)

RATIO = 1.5
MIN_DELTA = 2.0
MIN_WAYS = {"L1": 1, "L2": 8, "L3": 16}


def detect_associativity(rows, ratio=RATIO, min_delta=MIN_DELTA):
    """Devuelve {nivel: vías detectadas o None} con el criterio documentado.

    Se busca el primer k (>= MIN_WAYS del nivel) con un salto sostenido:
    mediana(k+1) y, si existe, mediana(k+2) deben superar a mediana(k)
    en el factor `ratio` y en al menos `min_delta` ciclos TSC.
    """
    values = {level: {} for level in ("L1", "L2", "L3")}
    for row in rows:
        level = row.get("level")
        if level not in values:
            continue
        try:
            ways = int(float(row.get("ways", "0")))
            cpl = to_float(row.get("cycles_per_load", ""))
        except (TypeError, ValueError):
            continue
        if ways <= 0 or cpl != cpl:
            continue
        values[level].setdefault(ways, []).append(cpl)
    result = {}
    for level in ("L1", "L2", "L3"):
        if not values[level]:
            continue
        med = {w: median(v) for w, v in values[level].items()}
        detected = None
        for k in sorted(med):
            if k < MIN_WAYS.get(level, 1):
                continue
            if k + 1 not in med:
                continue
            if med[k + 1] >= ratio * med[k] and med[k + 1] - med[k] >= min_delta:
                if k + 2 in med and (
                    med[k + 2] < ratio * med[k]
                    or med[k + 2] - med[k] < min_delta
                ):
                    continue
                detected = k
                break
        result[level] = detected
    return result


def associativity_from_csv(path: Path, ratio: float = RATIO,
                           min_delta: float = MIN_DELTA) -> dict[str, int | None]:
    return detect_associativity(read_rows(path), ratio=ratio, min_delta=min_delta)


def main() -> None:
    parser = argparse.ArgumentParser(description="Figura de asociatividad de caché (E1 asociatividad)")
    parser.add_argument("--machine-id", required=True)
    parser.add_argument("--session-id", default=None)
    parser.add_argument("--data-dir", type=Path, default=DATA_DIR)
    parser.add_argument("--out", type=Path, default=None)
    parser.add_argument("--table-csv", type=Path, default=None)
    args = parser.parse_args()

    filename = f"e1_assoc_{args.machine_id}.csv"
    path = find_data_file(args.machine_id, filename, args.data_dir, args.session_id)
    if path is None:
        raise SystemExit(f"no se encontró {filename} para {args.machine_id}")
    rows = read_rows(path)
    detected = detect_associativity(rows)

    import csv as _csv
    if args.table_csv is not None:
        args.table_csv.parent.mkdir(parents=True, exist_ok=True)
        grouped: dict[str, dict[int, list[float]]] = defaultdict(lambda: defaultdict(list))
        for r in rows:
            if r.get("level") in ("L1", "L2", "L3"):
                grouped[r["level"]][int(r["ways"])].append(to_float(r["cycles_per_load"]))
        with open(args.table_csv, "w", newline="", encoding="utf-8") as fh:
            w = _csv.writer(fh, lineterminator="\n")
            w.writerow(["level", "ways", "n", "median_cycles", "p5_cycles", "p95_cycles"])
            for level in ("L1", "L2", "L3"):
                for ways in sorted(grouped.get(level, {})):
                    vals = grouped[level][ways]
                    w.writerow([level, ways, len(vals), f"{median(vals):.4f}",
                                f"{p5(vals):.4f}", f"{p95(vals):.4f}"])

    plt = require_matplotlib()
    fig, axes = plt.subplots(1, 3, figsize=(11.0, 3.4), sharey=False)
    colors = {"L1": "#1f77b4", "L2": "#d62728", "L3": "#2ca02c"}
    titles = {"L1": "L1d", "L2": "L2", "L3": "L3"}
    for ax, level in zip(axes, ("L1", "L2", "L3")):
        grouped: dict[int, list[float]] = defaultdict(list)
        for r in rows:
            if r.get("level") == level:
                grouped[int(r["ways"])].append(to_float(r["cycles_per_load"]))
        xs = sorted(grouped)
        if not xs:
            ax.set_title(f"{titles[level]} (sin datos)")
            continue
        ys = [median(grouped[x]) for x in xs]
        lo = [p5(grouped[x]) for x in xs]
        hi = [p95(grouped[x]) for x in xs]
        ax.plot(xs, ys, marker="o", markersize=3, color=colors[level], label=titles[level])
        ax.fill_between(xs, lo, hi, color=colors[level], alpha=0.16)
        k = detected.get(level)
        if k is not None:
            ax.axvline(k + 0.5, color="black", linestyle="--", linewidth=1,
                       label=f"salto en {k}→{k+1}")
            ax.legend(fontsize=7)
        ax.set_xlabel("direcciones en el conjunto (ways)")
        ax.set_ylabel("ciclos TSC por acceso")
        ax.set_title(titles[level])
        ax.grid(alpha=0.22)
        ax.tick_params(labelsize=8)
    fig.suptitle(f"E1 asociatividad — {args.machine_id}", fontsize=10)
    fig.tight_layout()
    out = args.out or (FIGURES_DIR / f"e1_assoc_{args.machine_id}.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=300)
    print(f"figura: {out}")
    for level in ("L1", "L2", "L3"):
        print(f"{level}: asociatividad detectada = {detected.get(level)}")


if __name__ == "__main__":
    main()
