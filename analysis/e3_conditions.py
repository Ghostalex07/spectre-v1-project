#!/usr/bin/env python3
"""Comparativa E3 entre máquinas condición a condición.

No mezcla E3 legacy con el barrido nuevo ni promedia combinaciones distintas:
para cada ``(W, predictibilidad, array_bytes)`` usa el sobrecoste relativo y su
IC calculado con bloques emparejados. Solo entran sesiones válidas.
"""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path

from common import (
    DATA_DIR,
    FIGURES_DIR,
    bytes_label,
    e3_sweep_paths,
    fmt_num,
    machine_label,
    require_matplotlib,
    variant_label,
)
from compare_extended import read_exclusions
from compare_machines import discover_machines
from plot_e3_sweep import latest_design_version, load_sweep, overhead_table
from session_quality import valid_sessions

COLUMNS = [
    "machine_id",
    "design_version",
    "work_per_iter",
    "predictability_mode",
    "out_of_range_fraction",
    "array_bytes",
    "variant",
    "n_blocks",
    "baseline_cycles",
    "variant_cycles",
    "overhead_pct",
    "ci_low",
    "ci_high",
    "slowdown",
    "sessions",
]


def valid_sweep_rows(
    machine_id: str,
    data_dir: str | Path = DATA_DIR,
    excluded: dict[str, str] | None = None,
) -> list[dict[str, str]]:
    """Lecturas de E3 de sesiones válidas, sin excluidas."""
    if excluded is None:
        excluded = read_exclusions(Path(data_dir) / "excluded_sessions.txt")
    allowed = valid_sessions(machine_id, data_dir, excluded=excluded)
    rows: list[dict[str, str]] = []
    for path in e3_sweep_paths(machine_id, data_dir=data_dir):
        for row in load_sweep(machine_id, path=path):
            if row.get("session_id", "") in allowed:
                rows.append(row)
    return rows


def aggregate_rows(table: list[dict]) -> list[dict]:
    """Solo las filas agregadas por condición, no las de sesión."""
    return [row for row in table if row.get("scope") == "agregado"]


def condition_table(
    machine_id: str, rows: list[dict[str, str]], n_boot: int = 2_000
) -> list[dict]:
    """Una fila agregada por condición y variante, con IC por bloques."""
    if not rows:
        return []
    return aggregate_rows(overhead_table(rows, n_boot=n_boot, seed=12345))


def _write_csv(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({column: row.get(column, "") for column in COLUMNS})


def _write_md(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# E3 entre máquinas — condición a condición",
        "",
        "Solo sesiones válidas. El sobrecoste es relativo al baseline de la "
        "misma condición y el IC95 remuestrea bloques emparejados. No se "
        "comparan ciclos absolutos entre máquinas.",
        "",
        "| máquina | diseño | W | predictibilidad | array B | variante | bloques | "
        "base ciclos | var ciclos | sobrecoste % | IC95 | sesiones |",
        "|---|---|---|---:|---|---:|---:|---:|---:|---|---|",
    ]
    for row in rows:
        ci = (
            f"[{fmt_num(row['ci_low'])}, {fmt_num(row['ci_high'])}]"
            if not math.isnan(row["ci_low"])
            else "n/a"
        )
        lines.append(
            f"| `{row['machine_id']}` | `{row['design_version']}` | "
            f"{row['work_per_iter']} | "
            f"`{row['predictability_mode']}` | {row['array_bytes']} | "
            f"`{row['variant']}` | {row['n_blocks']} | "
            f"{fmt_num(row['baseline_cycles'])} | "
            f"{fmt_num(row['variant_cycles'])} | "
            f"{fmt_num(row['overhead_pct'])} | {ci} | `{row['sessions']}` |"
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def plot_conditions(table: list[dict], out_dir: Path) -> None:
    """Figura de sobrecoste frente a W por máquina, variante y array."""
    rows = [row for row in table if row.get("predictability_mode") == "inrange"]
    if not rows:
        return
    plt = require_matplotlib()
    machines = sorted({row["machine_id"] for row in rows})
    arrays = sorted({row["array_bytes"] for row in rows})
    variants = ["lfence", "mask"]
    colors = {
        "ryzen5pro5675u": "#4c78a8",
        "ryzen5pro4650g": "#f58518",
    }
    # Tamaño cercano al de impresión (\linewidth en la memoria) para que las
    # fuentes no se reduzcan al incluir la figura en el PDF.
    fig, axes = plt.subplots(
        len(arrays),
        len(variants),
        figsize=(5.0, 2.4 * len(arrays)),
        squeeze=False,
        sharex=True,
    )
    for i, array in enumerate(arrays):
        for j, variant in enumerate(variants):
            ax = axes[i][j]
            for machine in machines:
                machine_rows = [row for row in rows if row["machine_id"] == machine]
                if not machine_rows:
                    continue
                design = latest_design_version(machine_rows)
                selected = [
                    row
                    for row in machine_rows
                    if row["design_version"] == design
                    and row["array_bytes"] == array
                    and row["variant"] == variant
                ]
                selected.sort(key=lambda row: row["work_per_iter"])
                if not selected:
                    continue
                xs = [row["work_per_iter"] for row in selected]
                ys = [row["overhead_pct"] for row in selected]
                low = [row["overhead_pct"] - row["ci_low"] for row in selected]
                high = [row["ci_high"] - row["overhead_pct"] for row in selected]
                ax.errorbar(
                    xs,
                    ys,
                    yerr=[low, high],
                    marker="o",
                    capsize=2,
                    label=machine_label(machine),
                    color=colors.get(machine),
                )
            title_variant = "LFENCE" if variant == "lfence" else variant_label(variant)
            ax.set_title(f"{title_variant} · {bytes_label(array)}", fontsize=8)
            ax.set_xlabel("W (trabajo dependiente)", fontsize=7.5)
            ax.set_ylabel("sobrecoste (%)", fontsize=7.5)
            ax.tick_params(axis="both", labelsize=7)
            ax.grid(alpha=0.25)
            ax.legend(fontsize=6.8)
    tick_values = [0, 1, 2, 4, 8, 16, 32, 64]
    for ax in axes.flat:
        ax.set_xscale("symlog", linthresh=1)
        ax.set_xticks(tick_values)
        ax.set_xticklabels([str(value) for value in tick_values])
        ax.set_xlim(-0.5, 90)
        ax.tick_params(axis="x", labelbottom=True)
    fig.suptitle(
        "E3 entre máquinas — W, mitigación y tamaño de array (todos los índices en rango)",
        fontsize=8.5,
    )
    fig.tight_layout(w_pad=2.5)
    out = out_dir / "compare_e3_conditions.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print(f"figura: {out}")


def build_outputs(
    data_dir: str | Path = DATA_DIR, figures_dir: str | Path = FIGURES_DIR
) -> list[dict]:
    data_dir = Path(data_dir)
    figures_dir = Path(figures_dir)
    excluded = read_exclusions(data_dir / "excluded_sessions.txt")
    table: list[dict] = []
    for machine in discover_machines(data_dir):
        rows = valid_sweep_rows(machine, data_dir, excluded)
        table.extend(condition_table(machine, rows))

    if table:
        _write_csv(data_dir / "derived" / "e3_cross_machine.csv", table)
        _write_md(Path(data_dir).parent / "report" / "e3_cross_machine.md", table)
        plot_conditions(table, figures_dir)
        print(f"tabla E3 entre máquinas: {len(table)} filas")
    return table


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", default=str(DATA_DIR))
    parser.add_argument("--figures-dir", default=str(FIGURES_DIR))
    args = parser.parse_args()
    build_outputs(Path(args.data_dir), Path(args.figures_dir))


if __name__ == "__main__":
    main()
