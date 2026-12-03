#!/usr/bin/env python3
"""Compara E1 jerárquico normal (4 KiB) con la medida con huge pages.

Lee `e1_hierarchy_<machine>.csv` y `e1_hierarchy_hugepage_<machine>.csv` de la
misma máquina y genera:

- `data/derived/e1_hierarchy_hugepage.csv` con la mediana por tamaño y la
  memoria respaldada por huge pages (`anon_hugepages_kb`);
- `figures/e1_hierarchy_hugepage_<machine>.png` con las dos curvas.

Si una máquina no tiene la medida con huge pages, se omite con un aviso. No se
inventan puntos ni se mezclan sesiones distintas.
"""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path

from common import (
    DATA_DIR,
    FIGURES_DIR,
    find_data_file,
    machine_label,
    median,
    read_rows,
    require_matplotlib,
    to_float,
    to_int,
)
from plot_e1_hierarchy import load_tsc_mhz

COLUMNS = [
    "machine_id",
    "kind",
    "size_bytes",
    "n",
    "median_cycles",
    "median_ns",
    "anon_hugepages_kb",
]
KINDS = (
    ("4 KiB", "e1_hierarchy_{machine}.csv"),
    ("huge pages", "e1_hierarchy_hugepage_{machine}.csv"),
)
KIND_LABELS = {"4 KiB": "4 KiB", "huge pages": "páginas grandes (2 MiB)"}


def machines_with_hugepage(data_dir: Path) -> list[str]:
    machines = []
    for directory in sorted(Path(data_dir).iterdir()):
        if not directory.is_dir() or directory.name in {"derived", "simulation"}:
            continue
        if find_data_file(
            directory.name,
            f"e1_hierarchy_hugepage_{directory.name}.csv",
            data_dir=data_dir,
        ):
            machines.append(directory.name)
    return machines


def summarize_rows(rows: list[dict[str, str]]) -> list[dict]:
    groups: dict[int, list[dict[str, str]]] = {}
    for row in rows:
        size = to_int(row.get("working_set_bytes"), 0)
        if size > 0:
            groups.setdefault(size, []).append(row)
    result = []
    for size in sorted(groups):
        values = [
            to_float(row.get("cycles_per_load"))
            for row in groups[size]
            if not math.isnan(to_float(row.get("cycles_per_load")))
        ]
        if not values:
            continue
        huge = [
            to_float(row.get("anon_hugepages_kb"))
            for row in groups[size]
            if not math.isnan(to_float(row.get("anon_hugepages_kb")))
            and to_float(row.get("anon_hugepages_kb")) >= 0
        ]
        result.append(
            {
                "size_bytes": size,
                "n": len(values),
                "median_cycles": median(values),
                "anon_hugepages_kb": median(huge) if huge else float("nan"),
            }
        )
    return result


def build_table(data_dir: Path) -> list[dict]:
    rows: list[dict] = []
    for machine in machines_with_hugepage(data_dir):
        tsc_mhz = load_tsc_mhz(machine, data_dir)
        for kind, pattern in KINDS:
            path = find_data_file(
                machine, pattern.format(machine=machine), data_dir=data_dir
            )
            if path is None:
                print(f"aviso: {machine}: falta {pattern.format(machine=machine)}")
                continue
            for summary in summarize_rows(read_rows(path)):
                ns = (
                    summary["median_cycles"] * 1000.0 / tsc_mhz
                    if tsc_mhz == tsc_mhz and tsc_mhz > 0
                    else float("nan")
                )
                rows.append(
                    {
                        "machine_id": machine,
                        "kind": kind,
                        "size_bytes": summary["size_bytes"],
                        "n": summary["n"],
                        "median_cycles": summary["median_cycles"],
                        "median_ns": ns,
                        "anon_hugepages_kb": summary["anon_hugepages_kb"],
                    }
                )
    return rows


def write_csv(rows: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            formatted = {}
            for field in COLUMNS:
                value = row.get(field, "")
                if isinstance(value, float):
                    value = "" if math.isnan(value) else f"{value:.6f}"
                formatted[field] = value
            writer.writerow(formatted)


def plot_machine(rows: list[dict], machine: str, out: Path) -> None:
    plt = require_matplotlib()
    fig, ax = plt.subplots(figsize=(8.6, 4.6))
    colors = {"4 KiB": "#4c78a8", "huge pages": "#f58518"}
    for kind, _pattern in KINDS:
        selected = [
            row for row in rows if row["machine_id"] == machine and row["kind"] == kind
        ]
        if not selected:
            continue
        selected.sort(key=lambda row: row["size_bytes"])
        xs = [row["size_bytes"] / (1024 * 1024) for row in selected]
        ys = [row["median_ns"] for row in selected]
        if any(math.isnan(value) for value in ys):
            ys = [row["median_cycles"] for row in selected]
        ax.plot(
            xs,
            ys,
            marker="o",
            markersize=3,
            linewidth=1.6,
            color=colors[kind],
            label=KIND_LABELS.get(kind, kind),
        )
    ax.set_xscale("log", base=2)
    ax.set_xlabel("tamaño del working set (MiB)")
    ax.set_ylabel("latencia por carga (ns)")
    ax.set_title(
        f"E1 jerárquico — 4 KiB frente a páginas grandes ({machine_label(machine)})"
    )
    ax.grid(alpha=0.25, which="both")
    ax.legend()
    fig.tight_layout()
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=160)
    plt.close(fig)
    print(f"figura: {out}")


def build_outputs(
    data_dir: str | Path = DATA_DIR,
    figures_dir: str | Path = FIGURES_DIR,
    make_figures: bool = True,
) -> list[dict]:
    data_dir = Path(data_dir)
    rows = build_table(data_dir)
    if not rows:
        print("aviso: no hay medidas con huge pages para comparar")
        return []
    write_csv(rows, data_dir / "derived" / "e1_hierarchy_hugepage.csv")
    if make_figures:
        for machine in sorted({row["machine_id"] for row in rows}):
            plot_machine(
                rows,
                machine,
                Path(figures_dir) / f"e1_hierarchy_hugepage_{machine}.png",
            )
    print(f"E1 huge pages: {len(rows)} filas")
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", default=str(DATA_DIR))
    parser.add_argument("--figures-dir", default=str(FIGURES_DIR))
    parser.add_argument("--no-figures", action="store_true")
    args = parser.parse_args()
    build_outputs(
        Path(args.data_dir),
        Path(args.figures_dir),
        make_figures=not args.no_figures,
    )


if __name__ == "__main__":
    main()
