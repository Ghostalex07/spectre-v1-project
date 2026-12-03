#!/usr/bin/env python3
"""Efecto de reutilizar los mismos índices en el barrido E3 (diseño v1).

En el diseño v1 de `src/e3_sweep.c` los 200 000 índices se generaban una sola
vez por combinación y se reutilizaban en todas las variantes, repeticiones,
bloques y valores de W. Eso hace que la primera medida de cada variante en cada
condición de 64 MiB sea más lenta que el resto: los índices tocan unos 11 MiB
de líneas distintas, que caben en la L3 del 5675U (16 MiB) pero no en la del
4650G (4 MiB por CCX). El resto de medidas reaprovecha esas líneas.

Este script **no mide nada**: compara, con los CSV existentes, la primera
medida cronológica de cada variante en cada condición de 64 MiB con la mediana
de las demás medidas de la misma condición y variante. Además resume la
posición (0, 1 o 2) dentro del grupo aleatorizado de las tres variantes, para
separar el efecto de "primera medida" del efecto de "posición en el grupo".

Salidas:
  data/derived/e3_reuse_effect.csv     primera medida frente al resto
  data/derived/e3_reuse_positions.csv  mediana por posición en el grupo
  report/e3_reuse_effect.md            resumen legible

Solo usa sesiones válidas según `session_quality.valid_sessions`, de modo que
las sesiones excluidas no entran en las cifras. No mezcla el diseño v1 con el
v2: si aparece un CSV v2, se avisa y se omite.
"""

from __future__ import annotations

import argparse
import csv
import math
from collections import defaultdict
from pathlib import Path

from common import DATA_DIR, e3_sweep_paths, median, read_rows, to_float, to_int
from compare_extended import read_exclusions
from plot_e1_hierarchy import load_tsc_mhz
from session_quality import valid_sessions

DERIVED_DIR = DATA_DIR / "derived"
REPORT_DIR = Path(__file__).resolve().parent.parent / "report"
ARRAY_BYTES_64MIB = 64 * 1024 * 1024

FIRST_FIELDS = [
    "machine_id",
    "session_id",
    "session_index",
    "work_per_iter",
    "predictability_mode",
    "array_bytes",
    "variant",
    "n_rest",
    "first_cycles",
    "rest_median_cycles",
    "first_ns",
    "rest_median_ns",
    "delta_pct",
]
POSITION_FIELDS = [
    "machine_id",
    "session_id",
    "session_index",
    "work_per_iter",
    "predictability_mode",
    "array_bytes",
    "variant",
    "position",
    "n",
    "median_cycles",
    "median_ns",
]


def design_version(row: dict[str, str]) -> str:
    """v1 si la columna no existe; el CSV nuevo lleva design_version explícita."""
    return row.get("design_version") or "v1-reused"


def session_labels(machine_id: str, data_dir: Path) -> dict[str, str]:
    """S1, S2, ... en orden de session_id, incluidas las sesiones excluidas.

    El número de sesión no cambia al excluir una sesión: así S3 y S4 siguen
    siendo las mismas que en la documentación y en la memoria.
    """
    sessions = set()
    for path in e3_sweep_paths(machine_id, data_dir=data_dir):
        for row in read_rows(path):
            session = row.get("session_id", "")
            if session:
                sessions.add(session)
    return {session: f"S{i + 1}" for i, session in enumerate(sorted(sessions))}


def _ordered_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    """Añade el orden de aparición en el fichero (orden real de medida)."""
    return [{**row, "_order": str(index)} for index, row in enumerate(rows)]


def _ns(cycles: float, tsc_mhz: float) -> float:
    if math.isnan(cycles) or not tsc_mhz or math.isnan(tsc_mhz):
        return float("nan")
    return cycles * 1000.0 / tsc_mhz


def first_vs_rest(rows: list[dict[str, str]], tsc_mhz: float) -> list[dict]:
    """Primera medida de cada variante en cada condición frente al resto."""
    groups: dict[tuple, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        key = (
            to_int(row.get("work_per_iter")),
            row.get("predictability_mode", ""),
            to_int(row.get("array_bytes")),
            row.get("variant", ""),
            row.get("machine_id", ""),
            row.get("session_id", ""),
        )
        groups[key].append(row)

    result: list[dict] = []
    for key in sorted(groups):
        items = sorted(groups[key], key=lambda row: to_int(row.get("_order")))
        if len(items) < 2:
            continue
        first = to_float(items[0].get("cycles_per_iter"))
        rest = [
            to_float(row.get("cycles_per_iter"))
            for row in items[1:]
            if not math.isnan(to_float(row.get("cycles_per_iter")))
        ]
        if math.isnan(first) or not rest:
            continue
        rest_median = median(rest)
        delta = (
            100.0 * (first - rest_median) / rest_median if rest_median else float("nan")
        )
        work, mode, array_bytes, variant, machine_id, session_id = key
        result.append(
            {
                "machine_id": machine_id,
                "session_id": session_id,
                "work_per_iter": work,
                "predictability_mode": mode,
                "array_bytes": array_bytes,
                "variant": variant,
                "n_rest": len(rest),
                "first_cycles": first,
                "rest_median_cycles": rest_median,
                "first_ns": _ns(first, tsc_mhz),
                "rest_median_ns": _ns(rest_median, tsc_mhz),
                "delta_pct": delta,
            }
        )
    return result


def position_table(rows: list[dict[str, str]], tsc_mhz: float) -> list[dict]:
    """Mediana por posición (0, 1, 2) dentro del grupo de tres variantes."""
    groups: dict[tuple, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        key = (
            to_int(row.get("work_per_iter")),
            row.get("predictability_mode", ""),
            to_int(row.get("array_bytes")),
            to_int(row.get("block_id")),
            to_int(row.get("repetition")),
            row.get("machine_id", ""),
            row.get("session_id", ""),
        )
        groups[key].append(row)

    aggregated: dict[tuple, list[float]] = defaultdict(list)
    for key in sorted(groups):
        items = sorted(groups[key], key=lambda row: to_int(row.get("_order")))
        if len(items) != 3:
            # Un grupo incompleto no permite hablar de posición 0/1/2.
            continue
        work, mode, array_bytes, _block, _rep, machine_id, session_id = key
        for position, row in enumerate(items):
            variant = row.get("variant", "")
            value = to_float(row.get("cycles_per_iter"))
            if math.isnan(value):
                continue
            aggregated[
                (machine_id, session_id, work, mode, array_bytes, variant, position)
            ].append(value)

    result: list[dict] = []
    for key in sorted(aggregated):
        machine_id, session_id, work, mode, array_bytes, variant, position = key
        values = aggregated[key]
        result.append(
            {
                "machine_id": machine_id,
                "session_id": session_id,
                "work_per_iter": work,
                "predictability_mode": mode,
                "array_bytes": array_bytes,
                "variant": variant,
                "position": position,
                "n": len(values),
                "median_cycles": median(values),
                "median_ns": _ns(median(values), tsc_mhz),
            }
        )
    return result


def collect_machine(
    machine_id: str, data_dir: Path
) -> tuple[list[dict], list[dict], float, list[str]]:
    labels = session_labels(machine_id, data_dir)
    excluded = read_exclusions(data_dir / "excluded_sessions.txt")
    allowed = valid_sessions(machine_id, data_dir, excluded=excluded)
    tsc_mhz = load_tsc_mhz(machine_id, data_dir)

    rows: list[dict[str, str]] = []
    versions: set[str] = set()
    for path in e3_sweep_paths(machine_id, data_dir=data_dir):
        for row in read_rows(path):
            session = row.get("session_id", "")
            if session not in allowed:
                continue
            if to_int(row.get("array_bytes")) != ARRAY_BYTES_64MIB:
                continue
            version = design_version(row)
            versions.add(version)
            if version != "v1-reused":
                continue
            rows.append(row)

    first: list[dict] = []
    positions: list[dict] = []
    if rows:
        first = first_vs_rest(_ordered_rows(rows), tsc_mhz)
        positions = position_table(_ordered_rows(rows), tsc_mhz)
        for item in first:
            item["session_index"] = labels.get(item["session_id"], "")
        for item in positions:
            item["session_index"] = labels.get(item["session_id"], "")
    return first, positions, tsc_mhz, sorted(versions)


def _fmt(value: float, digits: int = 1) -> str:
    return "n/a" if math.isnan(value) else f"{value:.{digits}f}"


def write_csv(path: Path, fields: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            formatted = {}
            for field in fields:
                value = row.get(field, "")
                if isinstance(value, float):
                    value = "" if math.isnan(value) else f"{value:.6f}"
                formatted[field] = value
            writer.writerow(formatted)


def write_markdown(
    path: Path,
    first: list[dict],
    positions: list[dict],
    machines: list[str],
    tsc: dict[str, float],
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Efecto de reutilizar índices en E3 (diseño v1)",
        "",
        "Generado por `analysis/e3_reuse_effect.py` a partir de los CSV "
        "existentes. No se ha ejecutado ninguna campaña nueva ni se han "
        "modificado los datos crudos.",
        "",
        "En el diseño v1 los mismos 200 000 índices se reutilizaban en todas "
        "las medidas de una combinación. La primera medida de cada variante "
        "en una condición de 64 MiB paga los fallos de caché; las siguientes "
        "reaprovechan las mismas líneas. La tabla compara esa primera medida "
        "con la mediana del resto. `S1`, `S2`, ... numeran todas las sesiones "
        "de la máquina en orden de `session_id`, incluidas las excluidas.",
        "",
        "## Primera medida frente al resto (W = 0, inrange)",
        "",
        "| máquina | sesión | variante | primera (ns) | resto (ns) | diferencia |",
        "|---|---|---|---:|---:|---:|",
    ]
    for machine in machines:
        for row in first:
            if (
                row["machine_id"] == machine
                and row["work_per_iter"] == 0
                and row["predictability_mode"] == "inrange"
                and row["variant"] == "lfence"
            ):
                lines.append(
                    f"| `{machine}` | `{row['session_index']}` "
                    f"(`{row['session_id']}`) | `{row['variant']}` | "
                    f"{_fmt(row['first_ns'])} | {_fmt(row['rest_median_ns'])} | "
                    f"{_fmt(row['delta_pct'])} % |"
                )

    lines.extend(
        [
            "",
            "## Todas las condiciones de 64 MiB",
            "",
            "La tabla completa está en `data/derived/e3_reuse_effect.csv`. El "
            "efecto no aparece en todas las condiciones: dentro de cada "
            "combinación de array y predictibilidad los índices se generan una "
            "vez y se reutilizan en todos los valores de W, así que la primera "
            "condición (normalmente W = 0) es la que paga los fallos. En el "
            "5675U varias condiciones superan 1,10×; en el 4650G casi ninguna, "
            "porque su L3 por CCX (4 MiB) no retiene las ~11 MiB que tocan los "
            "índices y la mayoría de medidas ya van a memoria.",
            "",
            "| máquina | sesión | variante | condiciones | con primera > 1,10× | máximo |",
            "|---|---|---|---:|---:|---:|",
        ]
    )
    for machine in machines:
        for session_index in sorted(
            {row["session_index"] for row in first if row["machine_id"] == machine}
        ):
            for variant in ("baseline", "lfence", "mask"):
                ratios = [
                    row["first_ns"] / row["rest_median_ns"]
                    for row in first
                    if row["machine_id"] == machine
                    and row["session_index"] == session_index
                    and row["variant"] == variant
                    and row["rest_median_ns"] > 0
                ]
                if not ratios:
                    continue
                lines.append(
                    f"| `{machine}` | `{session_index}` | `{variant}` | "
                    f"{len(ratios)} | {sum(ratio > 1.10 for ratio in ratios)} | "
                    f"{max(ratios):.3f}× |"
                )

    lines.extend(
        [
            "",
            "## Posición dentro del grupo de tres variantes",
            "",
            "El orden de las tres variantes se aleatoriza en cada bloque y "
            "repetición. Esta tabla resume la mediana por posición (0, 1, 2) "
            "para W = 0 e `inrange`; la tabla completa está en "
            "`data/derived/e3_reuse_positions.csv`.",
            "",
            "| máquina | sesión | variante | posición 0 (ns) | posición 1 (ns) | posición 2 (ns) |",
            "|---|---|---|---:|---:|---:|",
        ]
    )
    for machine in machines:
        for row in positions:
            if (
                row["machine_id"] == machine
                and row["work_per_iter"] == 0
                and row["predictability_mode"] == "inrange"
                and row["array_bytes"] == ARRAY_BYTES_64MIB
            ):
                # Se emiten las tres posiciones de una vez al encontrar la 0.
                if row["position"] != 0:
                    continue
                siblings = [
                    item
                    for item in positions
                    if item["machine_id"] == machine
                    and item["session_id"] == row["session_id"]
                    and item["variant"] == row["variant"]
                    and item["work_per_iter"] == 0
                    and item["predictability_mode"] == "inrange"
                ]
                by_position = {item["position"]: item["median_ns"] for item in siblings}
                lines.append(
                    f"| `{machine}` | `{row['session_index']}` | "
                    f"`{row['variant']}` | {_fmt(by_position.get(0, float('nan')))} | "
                    f"{_fmt(by_position.get(1, float('nan')))} | "
                    f"{_fmt(by_position.get(2, float('nan')))} |"
                )

    lines.extend(
        [
            "",
            "La diferencia entre la primera medida y el resto no es un efecto "
            "de posición: la primera medida de una variante puede caer en "
            "cualquier posición del grupo. Es el estado de la caché al empezar "
            "la combinación. El diseño v2 (`design_version=v2-fresh-evict`) "
            "genera índices nuevos por bloque y expulsa la caché antes de cada "
            "medida, de modo que estas cifras v1 no se mezclan con las v2.",
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")


def build_outputs(
    data_dir: str | Path = DATA_DIR, report_dir: str | Path | None = None
) -> tuple[list[dict], list[dict]]:
    data_dir = Path(data_dir)
    report_dir = Path(report_dir) if report_dir else data_dir.parent / "report"
    machines = sorted(
        path.name
        for path in data_dir.iterdir()
        if path.is_dir() and path.name not in {"derived", "simulation"}
    )
    all_first: list[dict] = []
    all_positions: list[dict] = []
    tsc: dict[str, float] = {}
    analyzed: list[str] = []
    for machine in machines:
        first, positions, tsc_mhz, versions = collect_machine(machine, data_dir)
        if versions and any(version != "v1-reused" for version in versions):
            print(
                f"aviso: {machine}: hay datos E3 de diseño v2; "
                "este análisis solo usa v1-reused"
            )
        if not first:
            continue
        analyzed.append(machine)
        tsc[machine] = tsc_mhz
        all_first.extend(first)
        all_positions.extend(positions)

    if not all_first:
        print("aviso: no hay datos E3 v1 de 64 MiB para analizar")
        return [], []

    write_csv(data_dir / "derived" / "e3_reuse_effect.csv", FIRST_FIELDS, all_first)
    write_csv(
        data_dir / "derived" / "e3_reuse_positions.csv",
        POSITION_FIELDS,
        all_positions,
    )
    write_markdown(
        report_dir / "e3_reuse_effect.md",
        all_first,
        all_positions,
        analyzed,
        tsc,
    )
    print(
        "efecto de reutilización E3: "
        f"{len(all_first)} filas primera/resto, "
        f"{len(all_positions)} filas de posición"
    )
    return all_first, all_positions


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", default=str(DATA_DIR))
    parser.add_argument("--report-dir", default="")
    args = parser.parse_args()
    build_outputs(
        Path(args.data_dir), Path(args.report_dir) if args.report_dir else None
    )


if __name__ == "__main__":
    main()
