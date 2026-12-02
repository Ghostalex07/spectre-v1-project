"""Pruebas de la comparativa extendida: frecuencia y agregación de mesetas."""

from __future__ import annotations

import csv
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))

import compare_extended as ce  # noqa: E402


class FrequencyTest(unittest.TestCase):
    def test_parse_cpu_mhz_from_env(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "env.txt"
            path.write_text(
                "processor\t: 0\ncpu MHz\t\t: 2470.329\n",
                encoding="utf-8",
            )
            self.assertAlmostEqual(ce.env_frequency_mhz(path), 2470.329, places=3)

    def test_parse_cur_freq_khz_when_mhz_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "env.txt"
            path.write_text(
                "cpu3: governor=powersave\ncpu3: cur_freq_khz=4291952\n",
                encoding="utf-8",
            )
            self.assertAlmostEqual(ce.env_frequency_mhz(path), 4291.952, places=3)


class AggregationTest(unittest.TestCase):
    def test_read_exclusions_accepts_pipe_and_comments(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "excluded_sessions.txt"
            path.write_text(
                "# session_id | motivo\nslow | frecuencia baja\n",
                encoding="utf-8",
            )
            self.assertEqual(
                ce.read_exclusions(path),
                {"slow": "frecuencia baja"},
            )

    def test_repository_excludes_slow_ryzen_session(self) -> None:
        excluded = ce.read_exclusions()
        self.assertIn("20261124-200944", excluded)
        self.assertIn("2,4 GHz", excluded["20261124-200944"])

    def test_write_csv_accepts_rows_with_different_columns(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "rows.csv"
            ce._write_csv(
                path,
                [
                    {"machine_id": "cpu", "level": "L1d"},
                    {
                        "machine_id": "cpu",
                        "level": "L3",
                        "old_cycles_per_load": "30.0",
                        "old_ns": "12.261",
                    },
                ],
            )
            with open(path, newline="", encoding="utf-8") as handle:
                rows = list(csv.DictReader(handle))
            self.assertIn("old_ns", rows[0])
            self.assertEqual(rows[1]["old_ns"], "12.261")


if __name__ == "__main__":
    unittest.main()
