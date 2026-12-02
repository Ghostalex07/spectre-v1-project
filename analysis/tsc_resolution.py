#!/usr/bin/env python3
"""Resolución efectiva del TSC en E1 calibración y temporizador.

El TSC no avanza necesariamente de uno en uno: en estas máquinas lo hace en
pasos de ~10 ns. Se calcula el máximo común divisor de las diferencias entre
ciclos distintos para cada máquina, sesión y fuente.
"""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path

from common import (
    DATA_DIR,
    candidate_data_dirs,
    fmt_num,
    read_rows,
    to_float,
)
from compare_machines import discover_machines
from plot_e1_hierarchy import load_tsc_mhz

COLUMNS = [
    "machine_id",
    "session_id",
    "source",
    "n_values",
    "min_step_cycles",
    "tsc_mhz",
    "step_ns",
    "status",
]


def step_cycles(values: list[float]) -> int:
    """GCD de las diferencias entre ciclos distintos; 0 si no hay dos valores."""
    unique = sorted(
        {int(round(value)) for value in values if value == value and value >= 0}
    )
    if len(unique) < 2:
        return 0
    step = 0
    for previous, current in zip(unique, unique[1:]):
        step = math.gcd(step, current - previous)
    return step


def build_rows(data_dir: str | Path = DATA_DIR) -> list[dict[str, str]]:
    data_dir = Path(data_dir)
    rows: list[dict[str, str]] = []
    for machine in discover_machines(data_dir):
        tsc_mhz = load_tsc_mhz(machine, data_dir)
        for directory in candidate_data_dirs(machine, data_dir):
            session_id = "root" if directory == data_dir / machine else directory.name
            for source, filename in (
                ("calibracion", f"e1_{machine}.csv"),
                ("timer", f"e1_timer_{machine}.csv"),
            ):
                path = directory / filename
                if not path.is_file():
                    continue
                values = [to_float(row.get("cycles")) for row in read_rows(path)]
                values = [value for value in values if not math.isnan(value)]
                step = step_cycles(values)
                step_ns = (
                    step * 1000.0 / tsc_mhz
                    if tsc_mhz > 0 and step > 0
                    else float("nan")
                )
                rows.append(
                    {
                        "machine_id": machine,
                        "session_id": session_id,
                        "source": source,
                        "n_values": str(len(values)),
                        "min_step_cycles": str(step),
                        "tsc_mhz": fmt_num(tsc_mhz),
                        "step_ns": fmt_num(step_ns),
                        "status": "ok" if step > 0 and tsc_mhz > 0 else "PENDIENTE",
                    }
                )
    return rows


def write_csv(rows: list[dict[str, str]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def write_markdown(rows: list[dict[str, str]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Resolución efectiva del TSC",
        "",
        "El paso mínimo se obtiene como máximo común divisor de las diferencias",
        "entre valores distintos de `cycles` en E1 calibración y en E1",
        "temporizador. Un paso de ~10 ns significa que la mediana de un acierto",
        "queda cuantizada y no debe interpretarse como latencia exacta de L1d.",
        "",
        "| máquina | sesión | fuente | valores | paso ciclos | TSC MHz | paso ns | estado |",
        "|---|---|---|---:|---:|---:|---:|---|",
    ]
    for row in rows:
        lines.append(
            f"| `{row['machine_id']}` | `{row['session_id']}` | {row['source']} | "
            f"{row['n_values']} | {row['min_step_cycles']} | {row['tsc_mhz']} | "
            f"{row['step_ns']} | {row['status']} |"
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_outputs(
    data_dir: str | Path = DATA_DIR,
    csv_path: Path | None = None,
    md_path: Path | None = None,
) -> list[dict[str, str]]:
    data_dir = Path(data_dir)
    if csv_path is None:
        csv_path = data_dir / "derived" / "tsc_resolution.csv"
    if md_path is None:
        md_path = (
            Path(__file__).resolve().parent.parent / "report" / "tsc_resolution.md"
        )
    rows = build_rows(data_dir)
    write_csv(rows, csv_path)
    write_markdown(rows, md_path)
    print(f"resolución TSC: {csv_path} ({len(rows)} filas)")
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", default=str(DATA_DIR))
    parser.add_argument("--csv", default="")
    parser.add_argument("--md", default="")
    args = parser.parse_args()
    build_outputs(
        Path(args.data_dir),
        Path(args.csv) if args.csv else None,
        Path(args.md) if args.md else None,
    )


if __name__ == "__main__":
    main()
