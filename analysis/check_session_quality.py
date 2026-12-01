#!/usr/bin/env python3
"""Evalúa la estabilidad de frecuencia de una sesión con criterio robusto.

El criterio original usaba min/max y era dominado por muestras aisladas de
reposo. Este módulo usa el rango intercuartílico (p25-p75) de las muestras
`phase=during`, conserva min/max solo como auditoría y deja constancia del
criterio aplicado en cada salida.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import median, percentile  # noqa: E402

MAX_IQR_PCT = 10.0


def _values(lines: list[str], key: str) -> list[float]:
    pattern = re.compile(rf"{key}=(\S+)")
    out: list[float] = []
    for line in lines:
        match = pattern.search(line)
        if match and match.group(1) != "na":
            out.append(float(match.group(1)))
    return out


def _variation(values: list[float]) -> float:
    if not values or min(values) <= 0:
        return float("nan")
    return (max(values) - min(values)) / min(values) * 100.0


def evaluate(data_dir: str | Path, machine_id: str, session_id: str) -> dict:
    """Devuelve métricas y veredicto para una sesión."""
    path = (
        Path(data_dir)
        / machine_id
        / session_id
        / f"freq_{machine_id}_{session_id}.log"
    )
    if not path.is_file():
        raise SystemExit(f"No existe el registro de frecuencia: {path}")

    lines = path.read_text(encoding="utf-8").splitlines()
    during = [line for line in lines if "phase=during" in line]
    audit = [
        line
        for line in lines
        if "phase=before" in line or "phase=after" in line
    ]
    if not during:
        raise SystemExit(f"No hay muestras phase=during en {path}")

    result: dict = {
        "machine_id": machine_id,
        "session_id": session_id,
        "log": str(path),
        "criterion": "IQR(p25,p75) de phase=during <= 10%",
        "n_during": len(during),
    }
    for key, label in (
        ("scaling_cur_freq_khz", "scaling"),
        ("cpu_mhz", "cpu_mhz"),
    ):
        values = _values(during, key)
        if not values:
            raise SystemExit(f"No hay muestras de {key} en {path}")
        p25 = percentile(values, 25)
        p75 = percentile(values, 75)
        iqr_pct = (p75 - p25) / p25 * 100.0 if p25 > 0 else float("nan")
        result[label] = {
            "median": median(values),
            "p25": p25,
            "p75": p75,
            "iqr_pct": iqr_pct,
            "min": min(values),
            "max": max(values),
            "minmax_pct": _variation(values),
        }
        audit_values = _values(audit, key)
        result[label]["audit_minmax_pct"] = (
            _variation(audit_values) if audit_values else float("nan")
        )

    result["verdict"] = (
        "VALIDA"
        if max(
            result["scaling"]["iqr_pct"],
            result["cpu_mhz"]["iqr_pct"],
        )
        <= MAX_IQR_PCT
        else "NO VALIDA"
    )
    return result


def format_report(result: dict) -> str:
    """Texto listo para el informe de calidad."""
    scaling = result["scaling"]
    mhz = result["cpu_mhz"]
    lines = [
        f"Criterio: {result['criterion']}",
        f"Muestras phase=during: {result['n_during']}",
        "Frecuencia scaling_cur_freq (phase=during): "
        f"mediana={scaling['median']:.0f} kHz "
        f"p25={scaling['p25']:.0f} p75={scaling['p75']:.0f} "
        f"IQR={scaling['iqr_pct']:.1f}%",
        "Frecuencia cpu_mhz (phase=during): "
        f"mediana={mhz['median']:.3f} MHz "
        f"p25={mhz['p25']:.3f} p75={mhz['p75']:.3f} "
        f"IQR={mhz['iqr_pct']:.1f}%",
        "Auditoría min/max (phase=during): "
        f"scaling={scaling['minmax_pct']:.1f}% cpu_mhz={mhz['minmax_pct']:.1f}%",
        "Auditoría min/max (before/after): "
        f"scaling={scaling['audit_minmax_pct']:.1f}% "
        f"cpu_mhz={mhz['audit_minmax_pct']:.1f}%",
        f"VEREDICTO: {result['verdict']}",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--machine-id", required=True)
    parser.add_argument("--session-id", required=True)
    parser.add_argument("--data-dir", default=None)
    args = parser.parse_args()

    data_dir = args.data_dir or Path(__file__).resolve().parent.parent / "data"
    result = evaluate(data_dir, args.machine_id, args.session_id)
    sys.stdout.write(format_report(result))


if __name__ == "__main__":
    main()
