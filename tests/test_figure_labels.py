"""Pruebas de las etiquetas comunes de las figuras."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))

import common  # noqa: E402


class FigureLabelsTest(unittest.TestCase):
    def test_machine_labels_match_the_report(self) -> None:
        self.assertEqual(common.machine_label("ryzen5pro4650g"), "Zen 2 (4650G)")
        self.assertEqual(common.machine_label("ryzen5pro5675u"), "Zen 3 (5675U)")
        self.assertEqual(common.machine_label("otra_cpu"), "otra_cpu")

    def test_variant_labels_are_spanish(self) -> None:
        self.assertEqual(common.variant_label("baseline"), "variante base")
        self.assertEqual(common.variant_label("mask"), "máscara")
        self.assertEqual(common.variant_label("lfence"), "lfence")

    def test_bytes_labels(self) -> None:
        self.assertEqual(common.bytes_label(4096), "4 KiB")
        self.assertEqual(common.bytes_label(64 * 1024**2), "64 MiB")
        self.assertEqual(common.bytes_label(32 * 1024**2), "32 MiB")


if __name__ == "__main__":
    unittest.main()
