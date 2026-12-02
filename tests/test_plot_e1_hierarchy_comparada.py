"""La figura comparada debe incluir todas las máquinas con E1 y TSC."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))

import plot_e1_hierarchy_comparada as comparada  # noqa: E402


class HierarchyComparadaTest(unittest.TestCase):
    def test_all_machines_have_hierarchy_and_tsc(self) -> None:
        for machine_id in comparada.MACHINES:
            with self.subTest(machine=machine_id):
                by_size, tsc_mhz = comparada.load_machine(machine_id)
                self.assertTrue(by_size, f"sin E1 jerárquico para {machine_id}")
                self.assertGreater(tsc_mhz, 0, f"sin TSC para {machine_id}")


if __name__ == "__main__":
    unittest.main()
