"""Criterio de validez por meseta de L1d."""

from __future__ import annotations

import csv
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))

import common  # noqa: E402
import session_quality  # noqa: E402


def write_hierarchy(path: Path, machine: str, session: str, cycles: float) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for size in (4096, 8192, 16384):
        rows.append(
            {
                "machine_id": machine,
                "session_id": session,
                "timestamp": "2026-01-01T00:00:00Z",
                "working_set_bytes": str(size),
                "node_size_bytes": "64",
                "hops": "1000",
                "repetition": "0",
                "total_cycles": str(int(cycles * 1000)),
                "cycles_per_load": f"{cycles:.6f}",
                "seed": "1",
                "pinned_cpu": "2",
                "hugepage": "none",
            }
        )
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "machine_id",
                "session_id",
                "timestamp",
                "working_set_bytes",
                "node_size_bytes",
                "hops",
                "repetition",
                "total_cycles",
                "cycles_per_load",
                "seed",
                "pinned_cpu",
                "hugepage",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)


class SessionQualityTest(unittest.TestCase):
    def test_l1d_plateau_uses_4_to_16_kib(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp)
            machine = "cpu_a"
            write_hierarchy(
                data / machine / "s1" / f"e1_hierarchy_{machine}.csv",
                machine,
                "s1",
                4.0,
            )
            plateaus = session_quality.session_plateaus(machine, data)
            self.assertAlmostEqual(plateaus["s1"], 4.0)

    def test_sessions_within_three_percent_are_ok(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp)
            machine = "cpu_a"
            for session, cycles in (("s1", 4.0), ("s2", 4.1), ("s3", 5.0)):
                write_hierarchy(
                    data / machine / session / f"e1_hierarchy_{machine}.csv",
                    machine,
                    session,
                    cycles,
                )
            rows = session_quality.validity_table(machine, data)
            status = {row["session_id"]: row["status"] for row in rows}
            self.assertEqual(status, {"s1": "ok", "s2": "ok", "s3": "fuera"})
            self.assertEqual(
                session_quality.valid_sessions(machine, data), {"s1", "s2"}
            )

    def test_manual_exclusion_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp)
            machine = "cpu_a"
            write_hierarchy(
                data / machine / "s1" / f"e1_hierarchy_{machine}.csv",
                machine,
                "s1",
                4.0,
            )
            rows = session_quality.validity_table(
                machine, data, excluded={"s1": "motivo"}
            )
            self.assertEqual(rows[0]["status"], "excluida")
            self.assertEqual(
                session_quality.valid_sessions(
                    machine, data, excluded={"s1": "motivo"}
                ),
                set(),
            )


if __name__ == "__main__":
    unittest.main()
