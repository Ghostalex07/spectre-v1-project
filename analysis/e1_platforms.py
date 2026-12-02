#!/usr/bin/env python3
"""Compara las mesetas de E1 entre Zen 2 y Zen 3 en ns y ciclos de núcleo.

Lee `data/derived/e1_hierarchy_plateaus.csv` y genera una tabla derivada con
las mismas mesetas convertidas. La referencia L1d = 4 ciclos de núcleo es un
supuesto de la documentación de Zen 2/Zen 3, no una medida de este trabajo.
"""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path

from common import DATA_DIR, fmt_num, read_rows, to_float

ARCHITECTURES = {
    "ryzen5pro4650g": "Zen 2 / Renoir",
    "ryzen5pro5675u": "Zen 3 / Cezanne",
}
COLUMNS = [
    "machine_id",
    "architectura",
    "level",
    "cycles_per_load",
    "ci_low",
    "ci_high",
    "tsc_mhz",
    "ns",
    "ns_low",
    "ns_high",
    "core_cycles",
    "core_low",
    "core_high",
    "core_freq_ghz",
    "status",
]


def convert_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    l1d_by_machine: dict[str, float] = {}
    for row in rows:
        if row.get("level") == "L1d":
            value = to_float(row.get("cycles_per_load"))
            if not math.isnan(value) and value > 0:
                l1d_by_machine[row.get("machine_id", "")] = value

    converted: list[dict[str, str]] = []
    for row in rows:
        machine = row.get("machine_id", "")
        level = row.get("level", "")
        cycles = to_float(row.get("cycles_per_load"))
        ci_low = to_float(row.get("ci_low"))
        ci_high = to_float(row.get("ci_high"))
        tsc_mhz = to_float(row.get("tsc_mhz"))
        l1d = l1d_by_machine.get(machine, float("nan"))
        ns = cycles * 1000.0 / tsc_mhz if tsc_mhz > 0 else float("nan")
        ns_low = ci_low * 1000.0 / tsc_mhz if tsc_mhz > 0 else float("nan")
        ns_high = ci_high * 1000.0 / tsc_mhz if tsc_mhz > 0 else float("nan")
        core = 4.0 * cycles / l1d if l1d > 0 else float("nan")
        core_low = 4.0 * ci_low / l1d if l1d > 0 else float("nan")
        core_high = 4.0 * ci_high / l1d if l1d > 0 else float("nan")
        core_freq = 4.0 / ns if ns > 0 else float("nan")
        item = {
            "machine_id": machine,
            "architectura": ARCHITECTURES.get(machine, machine),
            "level": level,
            "cycles_per_load": fmt_num(cycles),
            "ci_low": fmt_num(ci_low),
            "ci_high": fmt_num(ci_high),
            "tsc_mhz": fmt_num(tsc_mhz),
            "ns": fmt_num(ns),
            "ns_low": fmt_num(ns_low),
            "ns_high": fmt_num(ns_high),
            "core_cycles": fmt_num(core),
            "core_low": fmt_num(core_low),
            "core_high": fmt_num(core_high),
            "core_freq_ghz": fmt_num(core_freq),
            "status": row.get("status", ""),
        }
        converted.append(item)
    return converted


def write_csv(rows: list[dict[str, str]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def write_markdown(rows: list[dict[str, str]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# E1 jerárquico: Zen 2 frente a Zen 3",
        "",
        "Conversión de las mesetas de `e1_hierarchy_plateaus.csv` a ns y a",
        "ciclos de núcleo aproximados. **L1d = 4 ciclos es una referencia",
        "supuesta** de la documentación de Zen 2/Zen 3, no un resultado de este",
        "trabajo; por eso la fila L1d solo fija la escala. L2, L3 y memoria son",
        "las conversiones que se interpretan, con la incertidumbre del supuesto",
        "y de la frecuencia TSC.",
        "",
        "| máquina | arquitectura | nivel | TSC MHz | ciclos | IC95 ciclos | ns | IC95 ns | ciclos núcleo aprox. | IC95 núcleo | frec. núcleo GHz |",
        "|---|---|---|---:|---:|---|---:|---|---:|---|---:|",
    ]
    for row in rows:
        lines.append(
            f"| `{row['machine_id']}` | {row['architectura']} | {row['level']} | "
            f"{row['tsc_mhz']} | {row['cycles_per_load']} | "
            f"[{row['ci_low']}, {row['ci_high']}] | {row['ns']} | "
            f"[{row['ns_low']}, {row['ns_high']}] | {row['core_cycles']} | "
            f"[{row['core_low']}, {row['core_high']}] | {row['core_freq_ghz']} |"
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_outputs(
    source: Path = DATA_DIR / "derived" / "e1_hierarchy_plateaus.csv",
    csv_path: Path = DATA_DIR / "derived" / "e1_zen2_vs_zen3.csv",
    md_path: Path | None = None,
) -> list[dict[str, str]]:
    if not source.is_file():
        raise SystemExit(f"No existe {source}; ejecuta antes plot_e1_hierarchy.py")
    rows = convert_rows(read_rows(source))
    write_csv(rows, csv_path)
    if md_path is None:
        md_path = (
            Path(__file__).resolve().parent.parent / "report" / "e1_zen2_vs_zen3.md"
        )
    write_markdown(rows, md_path)
    print(f"tabla Zen 2 vs Zen 3: {csv_path} ({len(rows)} filas)")
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source",
        default=str(DATA_DIR / "derived" / "e1_hierarchy_plateaus.csv"),
    )
    parser.add_argument(
        "--csv",
        default=str(DATA_DIR / "derived" / "e1_zen2_vs_zen3.csv"),
    )
    parser.add_argument("--md", default="")
    args = parser.parse_args()
    md_path = Path(args.md) if args.md else None
    build_outputs(Path(args.source), Path(args.csv), md_path)


if __name__ == "__main__":
    main()
