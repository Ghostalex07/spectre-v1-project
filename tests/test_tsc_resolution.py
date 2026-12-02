"""Pruebas de conversión E1 y resolución del TSC."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))

import e1_platforms  # noqa: E402
import tsc_resolution  # noqa: E402


class TscResolutionTest(unittest.TestCase):
    def test_gcd_of_tsc_steps(self) -> None:
        self.assertEqual(tsc_resolution.step_cycles([23, 46, 69, 92]), 23)
        self.assertEqual(tsc_resolution.step_cycles([37, 74, 111]), 37)
        self.assertEqual(tsc_resolution.step_cycles([10]), 0)
        self.assertEqual(tsc_resolution.step_cycles([]), 0)


class PlatformConversionTest(unittest.TestCase):
    def test_l2_converts_to_ns_and_core_cycles(self) -> None:
        rows = [
            {
                "machine_id": "cpu",
                "level": "L1d",
                "cycles_per_load": "4",
                "ci_low": "4",
                "ci_high": "4",
                "tsc_mhz": "2000",
            },
            {
                "machine_id": "cpu",
                "level": "L2",
                "cycles_per_load": "8",
                "ci_low": "7",
                "ci_high": "9",
                "tsc_mhz": "2000",
            },
        ]
        converted = e1_platforms.convert_rows(rows)
        l2 = converted[1]
        self.assertAlmostEqual(float(l2["ns"]), 4.0)
        self.assertAlmostEqual(float(l2["ns_low"]), 3.5)
        self.assertAlmostEqual(float(l2["core_cycles"]), 8.0)
        self.assertAlmostEqual(float(l2["core_low"]), 7.0)


if __name__ == "__main__":
    unittest.main()
