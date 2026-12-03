"""Pruebas del análisis del efecto de reutilizar índices en E3 v1."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))

import e3_reuse_effect as reuse  # noqa: E402


def row(
    variant: str,
    order: int,
    cycles: float,
    *,
    block: int = 0,
    rep: int = 0,
    work: int = 0,
    mode: str = "inrange",
) -> dict[str, str]:
    return {
        "machine_id": "cpu_a",
        "session_id": "s1",
        "variant": variant,
        "_order": str(order),
        "work_per_iter": str(work),
        "predictability_mode": mode,
        "array_bytes": str(reuse.ARRAY_BYTES_64MIB),
        "block_id": str(block),
        "repetition": str(rep),
        "cycles_per_iter": str(cycles),
    }


class FirstVsRestTest(unittest.TestCase):
    def test_first_is_the_first_chronological_measure(self) -> None:
        rows = [
            row("baseline", 0, 100.0),
            row("lfence", 1, 50.0),
            row("baseline", 2, 10.0, block=1),
            row("lfence", 3, 40.0, block=1),
        ]
        result = reuse.first_vs_rest(rows, tsc_mhz=1000.0)
        baseline = next(item for item in result if item["variant"] == "baseline")
        lfence = next(item for item in result if item["variant"] == "lfence")
        self.assertAlmostEqual(baseline["first_cycles"], 100.0)
        self.assertAlmostEqual(baseline["rest_median_cycles"], 10.0)
        self.assertAlmostEqual(baseline["first_ns"], 100.0)
        self.assertAlmostEqual(lfence["first_cycles"], 50.0)
        self.assertAlmostEqual(lfence["rest_median_cycles"], 40.0)

    def test_single_measure_has_no_comparison(self) -> None:
        result = reuse.first_vs_rest([row("baseline", 0, 10.0)], tsc_mhz=1000.0)
        self.assertEqual(result, [])


class PositionTableTest(unittest.TestCase):
    def test_positions_follow_file_order_inside_each_block(self) -> None:
        rows = [
            row("mask", 0, 30.0),
            row("baseline", 1, 10.0),
            row("lfence", 2, 50.0),
            row("lfence", 3, 52.0, block=1),
            row("baseline", 4, 12.0, block=1),
            row("mask", 5, 32.0, block=1),
        ]
        result = reuse.position_table(rows, tsc_mhz=1000.0)
        by_key = {
            (item["variant"], item["position"]): item["median_cycles"]
            for item in result
        }
        self.assertAlmostEqual(by_key[("mask", 0)], 30.0)
        self.assertAlmostEqual(by_key[("baseline", 1)], 11.0)
        self.assertAlmostEqual(by_key[("lfence", 2)], 50.0)
        self.assertAlmostEqual(by_key[("lfence", 0)], 52.0)
        self.assertAlmostEqual(by_key[("mask", 2)], 32.0)

    def test_incomplete_group_is_ignored(self) -> None:
        rows = [row("baseline", 0, 10.0), row("lfence", 1, 20.0)]
        self.assertEqual(reuse.position_table(rows, tsc_mhz=1000.0), [])


class DesignVersionTest(unittest.TestCase):
    def test_missing_column_is_v1(self) -> None:
        self.assertEqual(reuse.design_version({}), "v1-reused")
        self.assertEqual(
            reuse.design_version({"design_version": "v2-fresh-evict"}),
            "v2-fresh-evict",
        )


if __name__ == "__main__":
    unittest.main()
