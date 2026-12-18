#!/usr/bin/env python3
"""Figura comparada de calibración E1: dos paneles con eje Y logarítmico."""

from __future__ import annotations

import math

from common import (
    FIGURES_DIR,
    find_e1_path,
    machine_label,
    median,
    percentile,
    p5,
    p95,
    read_rows,
    require_matplotlib,
    to_float,
)
from plot_e1 import suggest_threshold


MACHINES = ("ryzen5pro5675u", "ryzen5pro4650g")


def fmt_short(value: float) -> str:
    """Número con coma decimal y sin ceros decimales innecesarios."""
    if math.isnan(value):
        return "n/a"
    text = f"{value:.2f}".rstrip("0").rstrip(".")
    return text.replace(".", ",")


def load_machine(machine_id: str) -> tuple[list[float], list[float], int]:
    rows = read_rows(find_e1_path(machine_id))
    hit = [to_float(row.get("cycles")) for row in rows if row.get("mode") == "hit"]
    miss = [to_float(row.get("cycles")) for row in rows if row.get("mode") == "miss"]
    hit = [value for value in hit if not math.isnan(value)]
    miss = [value for value in miss if not math.isnan(value)]
    return hit, miss, suggest_threshold(hit, miss)


def main() -> None:
    plt = require_matplotlib()
    # Tamaño cercano al de impresión (0.82\linewidth en la memoria) para que
    # las fuentes no se reduzcan al incluir la figura en el PDF.
    fig, axes = plt.subplots(1, 2, figsize=(3.95, 2.7), sharey=True)
    for ax, machine_id in zip(axes, MACHINES):
        hit, miss, threshold = load_machine(machine_id)
        xmax = percentile(miss, 99.5)
        bins = [xmax * i / 80 for i in range(81)]
        ax.hist(hit, bins=bins, alpha=0.65, label="acierto", color="#4c78a8")
        ax.hist(miss, bins=bins, alpha=0.40, label="fallo", color="#f58518")
        ax.axvline(threshold, color="black", linestyle="--", linewidth=1)
        ax.set_yscale("log")
        ax.set_xlim(0, xmax)
        ax.set_title(machine_label(machine_id), fontsize=8, pad=3)
        ax.set_xlabel("ciclos TSC", fontsize=8)
        ax.tick_params(axis="both", labelsize=7)
        ax.grid(alpha=0.2)
        ax.legend(fontsize=6.8, loc="upper right", framealpha=0.9)
        ax.text(
            0.98,
            0.72,
            f"umbral={fmt_short(threshold)}\nacierto={fmt_short(median(hit))} "
            f"[{fmt_short(p5(hit))}; {fmt_short(p95(hit))}]\n"
            f"fallo={fmt_short(median(miss))} "
            f"[{fmt_short(p5(miss))}; {fmt_short(p95(miss))}]",
            transform=ax.transAxes,
            ha="right",
            va="top",
            fontsize=6.2,
            bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.8},
        )
    axes[0].set_ylabel("muestras (escala log)", fontsize=8)
    fig.suptitle(
        "E1 calibración: separación acierto/fallo en las dos máquinas", fontsize=8.5
    )
    fig.tight_layout()
    out = FIGURES_DIR / "e1_calibracion_comparada.png"
    fig.savefig(out, dpi=300)
    print(f"figura: {out}")


if __name__ == "__main__":
    main()
