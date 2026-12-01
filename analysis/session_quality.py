"""Validez de sesiones basada en la meseta de L1d.

La frecuencia leída con el núcleo en reposo no representa la frecuencia durante
la medida. La latencia de L1d, en cambio, es fija en ciclos de núcleo: si una
sesión se midió a otra frecuencia, su meseta en ciclos TSC cambia de forma
proporcional. Usamos esa meseta como indicador de frecuencia en carga.
"""

from __future__ import annotations

from pathlib import Path

from common import DATA_DIR, e1_hierarchy_paths, median, read_rows

L1D_MIN_BYTES = 4096
L1D_MAX_BYTES = 16384
DEFAULT_MAX_DEVIATION = 0.03


def l1d_plateau(rows: list[dict[str, str]]) -> float:
    """Mediana de ciclos/carga en la meseta de L1d (4–16 KiB)."""
    values = []
    for row in rows:
        size = float(row.get("working_set_bytes", "nan"))
        cycles = float(row.get("cycles_per_load", "nan"))
        if L1D_MIN_BYTES <= size <= L1D_MAX_BYTES and cycles == cycles:
            values.append(cycles)
    return median(values) if values else float("nan")


def session_plateaus(
    machine_id: str, data_dir: str | Path = DATA_DIR
) -> dict[str, float]:
    plateaus: dict[str, float] = {}
    for path in e1_hierarchy_paths(machine_id, data_dir=data_dir):
        session_id = path.parent.name
        value = l1d_plateau(read_rows(path))
        if value == value:
            plateaus[session_id] = value
    return plateaus


def read_exclusions(path: str | Path) -> dict[str, str]:
    path = Path(path)
    if not path.is_file():
        return {}
    excluded: dict[str, str] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "|" in line:
            session_id, reason = line.split("|", 1)
        elif "\t" in line:
            session_id, reason = line.split("\t", 1)
        else:
            session_id, reason = line, ""
        excluded[session_id.strip()] = reason.strip()
    return excluded


def validity_table(
    machine_id: str,
    data_dir: str | Path = DATA_DIR,
    max_deviation: float = DEFAULT_MAX_DEVIATION,
    excluded: dict[str, str] | None = None,
) -> list[dict]:
    """Una fila por sesión, con su meseta L1d y el veredicto de frecuencia."""
    if excluded is None:
        excluded = read_exclusions(Path(data_dir) / "excluded_sessions.txt")
    plateaus = session_plateaus(machine_id, data_dir)
    if not plateaus:
        return []
    center = median(list(plateaus.values()))
    rows = []
    for session_id, value in sorted(plateaus.items()):
        deviation = abs(value - center) / center if center else float("nan")
        valid = deviation <= max_deviation
        if session_id in excluded:
            status = "excluida"
            note = excluded[session_id]
        elif valid:
            status = "ok"
            note = f"L1d a {100 * deviation:.2f} % de la mediana"
        else:
            status = "fuera"
            note = f"L1d a {100 * deviation:.2f} % de la mediana; límite {100 * max_deviation:.0f} %"
        rows.append(
            {
                "machine_id": machine_id,
                "session_id": session_id,
                "l1d_cycles": value,
                "l1d_median": center,
                "deviation_pct": 100 * deviation,
                "status": status,
                "note": note,
            }
        )
    return rows


def valid_sessions(
    machine_id: str,
    data_dir: str | Path = DATA_DIR,
    max_deviation: float = DEFAULT_MAX_DEVIATION,
    excluded: dict[str, str] | None = None,
) -> set[str]:
    return {
        row["session_id"]
        for row in validity_table(machine_id, data_dir, max_deviation, excluded)
        if row["status"] == "ok"
    }
