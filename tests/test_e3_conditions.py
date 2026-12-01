"""Comparativa E3 entre máquinas condición a condición."""

from __future__ import annotations

import csv
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))

import common  # noqa: E402
import e3_conditions  # noqa: E402


HEADER = [
    "machine_id",
    "session_id",
    "timestamp",
    "variant",
    "flags",
    "work_per_iter",
    "predictability_mode",
    "out_of_range_fraction",
    "array_bytes",
    "iterations",
    "repetition",
    "block_id",
    "total_cycles",
    "cycles_per_iter",
    "seed",
    "cpu_pinned",
]


def write_hierarchy(session_dir: Path, machine: str, l1d_cycles: float) -> None:
    path = session_dir / f"e1_hierarchy_{machine}.csv"
    row = {
        "machine_id": machine,
        "session_id": session_dir.name,
        "timestamp": "2026-01-01T00:00:00Z",
        "working_set_bytes": "8192",
        "node_size_bytes": "64",
        "hops": "1000",
        "repetition": "0",
        "total_cycles": str(int(l1d_cycles * 1000)),
        "cycles_per_load": str(l1d_cycles),
        "seed": "1",
        "hugepage": "none",
    }
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(common.HIERARCHY_COLUMNS))
        writer.writeheader()
        writer.writerow(row)


def write_sweep(path: Path, session_id: str, machine: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for block in range(2):
        for variant, cycles in (("baseline", 10.0), ("lfence", 20.0), ("mask", 11.0)):
            rows.append(
                {
                    "machine_id": machine,
                    "session_id": session_id,
                    "timestamp": "2026-01-01T00:00:00Z",
                    "variant": variant,
                    "flags": "-O2",
                    "work_per_iter": "0",
                    "predictability_mode": "inrange",
                    "out_of_range_fraction": "0",
                    "array_bytes": "4096",
                    "iterations": "100",
                    "repetition": "0",
                    "block_id": str(block),
                    "total_cycles": str(cycles * 100),
                    "cycles_per_iter": str(cycles),
                    "seed": "1",
                    "cpu_pinned": "2",
                }
            )
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)


class E3ConditionsTest(unittest.TestCase):
    def test_valid_sweep_rows_skips_excluded_sessions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp)
            write_sweep(data / "cpu_a" / "s1" / "e3_sweep_cpu_a_s1.csv", "s1", "cpu_a")
            write_sweep(data / "cpu_a" / "s2" / "e3_sweep_cpu_a_s2.csv", "s2", "cpu_a")
            write_hierarchy(data / "cpu_a" / "s1", "cpu_a", 4.0)
            write_hierarchy(data / "cpu_a" / "s2", "cpu_a", 4.0)
            rows = e3_conditions.valid_sweep_rows("cpu_a", data, {"s2": "excluida"})
            self.assertEqual({row["session_id"] for row in rows}, {"s1"})

    def test_valid_sweep_rows_skips_l1d_outlier(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp)
            for session, cycles in (("s1", 4.0), ("s2", 4.0), ("s3", 8.0)):
                write_sweep(
                    data / "cpu_a" / session / f"e3_sweep_cpu_a_{session}.csv",
                    session,
                    "cpu_a",
                )
                write_hierarchy(data / "cpu_a" / session, "cpu_a", cycles)
            rows = e3_conditions.valid_sweep_rows("cpu_a", data, {})
            self.assertEqual({row["session_id"] for row in rows}, {"s1", "s2"})

    def test_condition_rows_only_returns_aggregates(self) -> None:
        table = [
            {"scope": "session", "variant": "lfence"},
            {"scope": "agregado", "variant": "lfence"},
        ]
        self.assertEqual(
            e3_conditions.aggregate_rows(table),
            [{"scope": "agregado", "variant": "lfence"}],
        )

    def test_condition_table_aggregates_valid_sessions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp)
            write_sweep(data / "cpu_a" / "s1" / "e3_sweep_cpu_a_s1.csv", "s1", "cpu_a")
            write_sweep(data / "cpu_a" / "s2" / "e3_sweep_cpu_a_s2.csv", "s2", "cpu_a")
            write_hierarchy(data / "cpu_a" / "s1", "cpu_a", 4.0)
            write_hierarchy(data / "cpu_a" / "s2", "cpu_a", 4.0)
            rows = e3_conditions.valid_sweep_rows("cpu_a", data, {})
            table = e3_conditions.condition_table("cpu_a", rows, n_boot=200)
            self.assertTrue(table)
            self.assertTrue(all(row["scope"] == "agregado" for row in table))
            lfence = next(row for row in table if row["variant"] == "lfence")
            self.assertAlmostEqual(lfence["overhead_pct"], 100.0, places=6)


if __name__ == "__main__":
    unittest.main()
