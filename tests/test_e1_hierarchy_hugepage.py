"""Pruebas de la comparación E1 normal frente a huge pages."""

from __future__ import annotations

import csv
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))

import plot_e1_hierarchy_hugepage as hugepage  # noqa: E402


def write_rows(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def hierarchy_row(size: int, cycles: float, anon: int, huge: str) -> dict:
    return {
        "machine_id": "cpu_a",
        "session_id": "s1",
        "timestamp": "2026-01-01T00:00:00Z",
        "working_set_bytes": str(size),
        "node_size_bytes": "64",
        "hops": "1000",
        "repetition": "0",
        "total_cycles": str(int(cycles * 1000)),
        "cycles_per_load": f"{cycles:.6f}",
        "seed": "1",
        "pinned_cpu": "0",
        "hugepage": huge,
        "anon_hugepages_kb": str(anon),
    }


class HugepageComparisonTest(unittest.TestCase):
    def test_builds_derived_table_and_ns(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "data"
            machine = data / "cpu_a"
            machine.mkdir(parents=True)
            write_rows(
                machine / "e1_hierarchy_cpu_a.csv",
                [
                    hierarchy_row(4096, 4.0, 0, "none"),
                    hierarchy_row(2097152, 20.0, 0, "none"),
                ],
            )
            write_rows(
                machine / "e1_hierarchy_hugepage_cpu_a.csv",
                [
                    hierarchy_row(4096, 4.0, 0, "none"),
                    hierarchy_row(2097152, 15.0, 2048, "madvise"),
                ],
            )
            write_rows(
                machine / "tsc_freq_cpu_a.csv",
                [
                    {
                        "machine_id": "cpu_a",
                        "repetition": "0",
                        "tsc_mhz": "2000.0",
                    }
                ],
            )
            rows = hugepage.build_outputs(
                data, Path(tmp) / "figures", make_figures=False
            )
            self.assertEqual(len(rows), 4)
            self.assertTrue((data / "derived" / "e1_hierarchy_hugepage.csv").is_file())
            huge = next(
                row
                for row in rows
                if row["kind"] == "huge pages" and row["size_bytes"] == 2097152
            )
            self.assertAlmostEqual(huge["median_cycles"], 15.0)
            self.assertAlmostEqual(huge["median_ns"], 7.5)
            self.assertAlmostEqual(huge["anon_hugepages_kb"], 2048.0)

    def test_no_hugepage_data_is_not_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "data"
            (data / "cpu_a").mkdir(parents=True)
            write_rows(
                data / "cpu_a" / "e1_hierarchy_cpu_a.csv",
                [hierarchy_row(4096, 4.0, 0, "none")],
            )
            self.assertEqual(hugepage.build_outputs(data, Path(tmp)), [])


if __name__ == "__main__":
    unittest.main()
