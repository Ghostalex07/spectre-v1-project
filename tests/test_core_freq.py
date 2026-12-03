"""Pruebas de la medida de frecuencia de núcleo y su conversión."""

from __future__ import annotations

import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))

import plot_e1_hierarchy as hierarchy  # noqa: E402


class CoreFreqBinaryTest(unittest.TestCase):
    def setUp(self) -> None:
        self.binary = ROOT / "bin" / "core_freq"
        if not self.binary.is_file():
            self.skipTest("bin/core_freq no está compilado")

    def test_binary_writes_plausible_frequency(self) -> None:
        virt = subprocess.run(
            ["systemd-detect-virt"], capture_output=True, text=True, check=False
        )
        if virt.stdout.strip() not in ("", "none"):
            self.skipTest("frecuencia no fiable en máquina virtual")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "core_freq.csv"
            subprocess.run(
                [
                    str(self.binary),
                    "--machine-id",
                    "smoke",
                    "--session-id",
                    "s1",
                    "--phase",
                    "before",
                    "--adds",
                    "2000000",
                    "--reps",
                    "2",
                    "--warmup-adds",
                    "1000000",
                    "--tsc-interval-ms",
                    "20",
                    "--out",
                    str(out),
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            with open(out, newline="", encoding="utf-8") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(len(rows), 2)
            self.assertEqual(rows[0]["phase"], "before")
            self.assertEqual({row["adds"] for row in rows}, {"2000000"})
            for row in rows:
                self.assertGreater(float(row["tsc_delta"]), 0.0)
                self.assertGreater(float(row["tsc_mhz"]), 0.0)
                self.assertGreater(float(row["core_freq_ghz"]), 0.2)
                self.assertLess(float(row["core_freq_ghz"]), 8.0)


class CoreCyclesConversionTest(unittest.TestCase):
    def test_measured_frequency_is_used_without_l1d_assumption(self) -> None:
        rows = [
            {
                "machine_id": "cpu_a",
                "session_id": "s1",
                "working_set_bytes": "4096",
                "cycles_per_load": "4.0",
                "hugepage": "none",
            },
            {
                "machine_id": "cpu_a",
                "session_id": "s1",
                "working_set_bytes": "8192",
                "cycles_per_load": "4.0",
                "hugepage": "none",
            },
        ]
        cache = {"L1d": 32768}
        blocks = hierarchy.build_plateaus(
            "cpu_a",
            rows,
            cache,
            n_boot=100,
            seed=1,
            tsc_mhz=2000.0,
            core_freq_ghz=3.5,
        )
        l1 = next(block for block in blocks if block["level"] == "L1d")
        self.assertAlmostEqual(l1["ns"], 2.0)
        # Conversión antigua: 4 ciclos de núcleo por definición.
        self.assertAlmostEqual(l1["core_cycles"], 4.0)
        self.assertAlmostEqual(l1["core_freq_ghz"], 2.0)
        # Conversión nueva: 2 ns a 3,5 GHz.
        self.assertAlmostEqual(l1["core_cycles_measured"], 7.0)
        self.assertAlmostEqual(l1["core_freq_measured_ghz"], 3.5)

    def test_missing_core_frequency_leaves_measured_columns_empty(self) -> None:
        rows = [
            {
                "machine_id": "cpu_a",
                "session_id": "s1",
                "working_set_bytes": "4096",
                "cycles_per_load": "4.0",
                "hugepage": "none",
            }
        ]
        blocks = hierarchy.build_plateaus(
            "cpu_a", rows, {"L1d": 32768}, n_boot=50, seed=1, tsc_mhz=2000.0
        )
        l1 = next(block for block in blocks if block["level"] == "L1d")
        self.assertNotIn("core_cycles_measured", l1)
        self.assertEqual(l1["core_freq_measured_ghz"], "")


if __name__ == "__main__":
    unittest.main()
