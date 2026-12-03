#!/usr/bin/env python3
"""Regenera todas las figuras y tablas a partir de los datos crudos."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from common import (
    DATA_DIR,
    e1_hierarchy_paths,
    e1_path,
    e3_sweep_paths,
)

ANALYSIS = Path(__file__).resolve().parent
ROOT = ANALYSIS.parent


def run(*args: str) -> None:
    print("+", " ".join(args))
    subprocess.run(args, cwd=ROOT, check=True)


def discover_machines() -> list[str]:
    machines = []
    for directory in sorted(DATA_DIR.iterdir()):
        if not directory.is_dir() or directory.name in {"derived", "simulation"}:
            continue
        if list(directory.glob("e1_*.csv")) or list(directory.glob("*/e1_*.csv")):
            machines.append(directory.name)
    return machines


def hierarchy_machines(
    machines: list[str], data_dir: str | Path = DATA_DIR
) -> list[str]:
    """Máquinas con E1 jerárquico, para analizarlas en una sola pasada."""
    return [
        machine
        for machine in machines
        if e1_hierarchy_paths(machine, data_dir=data_dir)
    ]


def hierarchy_command(machines: list[str]) -> list[str] | None:
    """Comando único de `plot_e1_hierarchy.py` con todas las máquinas.

    Llamarlo una vez evita que la tabla global ``e1_hierarchy_plateaus`` se
    sobrescriba máquina a máquina.
    """
    if not machines:
        return None
    command = [sys.executable, str(ANALYSIS / "plot_e1_hierarchy.py")]
    for machine in machines:
        command.extend(["--machine-id", machine])
    return command


def sweep_machines(machines: list[str], data_dir: str | Path = DATA_DIR) -> list[str]:
    """Máquinas con barrido E3, para analizarlas en una sola pasada."""
    return [
        machine for machine in machines if e3_sweep_paths(machine, data_dir=data_dir)
    ]


def e3_sweep_command(machines: list[str]) -> list[str] | None:
    """Comando único de `plot_e3_sweep.py` con todas las máquinas.

    Llamarlo una vez evita que la tabla global ``e3_sweep_overhead`` se
    sobrescriba máquina a máquina.
    """
    if not machines:
        return None
    command = [sys.executable, str(ANALYSIS / "plot_e3_sweep.py")]
    for machine in machines:
        command.extend(["--machine-id", machine])
    return command


def main() -> None:
    python = sys.executable
    machines = discover_machines()
    if not machines:
        raise SystemExit("No hay máquinas con datos E1 en data/")

    for machine in machines:
        if e1_path(machine).is_file():
            run(python, str(ANALYSIS / "plot_e1.py"), "--machine-id", machine)
        if list((DATA_DIR / machine).glob("e3_*.csv")):
            run(python, str(ANALYSIS / "plot_e3.py"), "--machine-id", machine)

    hierarchy = hierarchy_machines(machines)
    command = hierarchy_command(hierarchy)
    if command:
        run(*command)

    sweep = sweep_machines(machines)
    command = e3_sweep_command(sweep)
    if command:
        run(*command)

    run(python, str(ANALYSIS / "plot_e1_comparada.py"))
    run(python, str(ANALYSIS / "plot_e1_hierarchy_comparada.py"))
    run(python, str(ANALYSIS / "plot_e1_hierarchy_hugepage.py"))
    run(python, str(ANALYSIS / "e1_platforms.py"))
    run(python, str(ANALYSIS / "tsc_resolution.py"))
    run(python, str(ANALYSIS / "compare_machines.py"))
    run(python, str(ANALYSIS / "compare_extended.py"))
    run(python, str(ANALYSIS / "e3_conditions.py"))
    run(python, str(ANALYSIS / "e3_reuse_effect.py"))
    run(python, str(ANALYSIS / "summarize_results.py"))
    run(python, str(ANALYSIS / "revision_externa.py"))
    run(python, str(ANALYSIS / "validate_data.py"))


if __name__ == "__main__":
    main()
