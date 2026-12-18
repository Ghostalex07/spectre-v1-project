#!/usr/bin/env python3
"""Figura conjunta de E1 jerárquico en nanosegundos para Zen 2 y Zen 3."""

from __future__ import annotations

import math
from collections import defaultdict
from pathlib import Path

from common import (
    DATA_DIR,
    FIGURES_DIR,
    find_data_file,
    median,
    p5,
    p95,
    read_rows,
    require_matplotlib,
    to_float,
)

MACHINES = ("ryzen5pro5675u", "ryzen5pro4650g")


def load_machine(machine_id: str) -> tuple[dict[int, list[float]], float]:
    hierarchy = find_data_file(machine_id, f"e1_hierarchy_{machine_id}.csv")
    tsc_path = find_data_file(machine_id, f"tsc_freq_{machine_id}.csv")
    if tsc_path is None:
        # La sesión canónica puede no contener el TSC: run_tsc_freq lo guarda
        # en la raíz de la máquina cuando se ejecuta sin SESSION_ID.
        root_tsc = Path(DATA_DIR) / machine_id / f"tsc_freq_{machine_id}.csv"
        if root_tsc.is_file():
            tsc_path = root_tsc
    if hierarchy is None or tsc_path is None:
        return {}, float("nan")
    tsc_values = [to_float(row.get("tsc_mhz")) for row in read_rows(tsc_path)]
    tsc_values = [value for value in tsc_values if not math.isnan(value)]
    tsc_mhz = median(tsc_values) if tsc_values else float("nan")
    by_size: dict[int, list[float]] = defaultdict(list)
    for row in read_rows(hierarchy):
        size = int(to_float(row.get("working_set_bytes")))
        cycles = to_float(row.get("cycles_per_load"))
        if size > 0 and not math.isnan(cycles):
            by_size[size].append(cycles)
    return by_size, tsc_mhz


def main() -> None:
    plt = require_matplotlib()
    # Tamaño cercano al de impresión (0.82\linewidth en la memoria).
    fig, ax = plt.subplots(figsize=(3.95, 3.0))
    colors = {"ryzen5pro5675u": "#4c78a8", "ryzen5pro4650g": "#f58518"}
    labels = {"ryzen5pro5675u": "Zen 3 (5675U)", "ryzen5pro4650g": "Zen 2 (4650G)"}
    for machine_id in MACHINES:
        by_size, tsc_mhz = load_machine(machine_id)
        if not by_size or math.isnan(tsc_mhz):
            continue
        xs = sorted(by_size)
        ns = [median(by_size[size]) * 1000.0 / tsc_mhz for size in xs]
        low = [p5(by_size[size]) * 1000.0 / tsc_mhz for size in xs]
        high = [p95(by_size[size]) * 1000.0 / tsc_mhz for size in xs]
        mib = [size / (1024 * 1024) for size in xs]
        ax.plot(
            mib,
            ns,
            marker="o",
            markersize=2.5,
            label=labels[machine_id],
            color=colors[machine_id],
        )
        ax.fill_between(mib, low, high, color=colors[machine_id], alpha=0.16)
    ax.axvline(4, color="#555555", linestyle=":", linewidth=1)
    ax.axvline(16, color="#555555", linestyle=":", linewidth=1)
    ax.text(
        4,
        0.98,
        "4 MiB (L3/CCX Zen 2)",
        rotation=90,
        va="top",
        ha="right",
        fontsize=6.5,
        transform=ax.get_xaxis_transform(),
    )
    ax.text(
        16,
        0.98,
        "16 MiB (L3 Zen 3)",
        rotation=90,
        va="top",
        ha="right",
        fontsize=6.5,
        transform=ax.get_xaxis_transform(),
    )
    ax.set_xscale("log", base=2)
    ax.set_yscale("log")
    ax.set_xlabel("tamaño del conjunto de trabajo (MiB)", fontsize=8)
    ax.set_ylabel("latencia por carga (ns)", fontsize=8)
    ax.set_title("E1 jerárquico: latencia en ns, mediana y banda p5–p95", fontsize=8.5)
    ax.tick_params(axis="both", labelsize=7)
    ax.grid(alpha=0.22)
    ax.legend(fontsize=7)
    fig.tight_layout()
    out = FIGURES_DIR / "e1_hierarchy_ns_comparada.png"
    fig.savefig(out, dpi=300)
    print(f"figura: {out}")


if __name__ == "__main__":
    main()
