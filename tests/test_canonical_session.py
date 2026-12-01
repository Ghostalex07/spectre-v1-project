"""La sesión canónica debe ganar al criterio de mtime."""

from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))

import common  # noqa: E402
import plot_e1_hierarchy as hierarchy  # noqa: E402


class CanonicalSessionTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.data = Path(self.tmp.name)
        self.machine = "cpu_a"
        self.machine_dir = self.data / self.machine
        self.old = self.machine_dir / "s_old"
        self.new = self.machine_dir / "s_new"
        self.old.mkdir(parents=True)
        self.new.mkdir(parents=True)
        self.old_e1 = self.old / f"e1_{self.machine}.csv"
        self.new_e1 = self.new / f"e1_{self.machine}.csv"
        self.old_e1.write_text("", encoding="utf-8")
        self.new_e1.write_text("", encoding="utf-8")
        os.utime(self.old_e1, (1_000, 1_000))
        os.utime(self.new_e1, (2_000, 2_000))

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_without_canonical_uses_latest_mtime(self) -> None:
        self.assertEqual(
            common.find_e1_path(self.machine, data_dir=self.data),
            self.new_e1,
        )

    def test_canonical_session_overrides_mtime(self) -> None:
        (self.machine_dir / "canonical_session.txt").write_text(
            "# sesión principal\ns_old\n", encoding="utf-8"
        )
        self.assertEqual(
            common.find_e1_path(self.machine, data_dir=self.data),
            self.old_e1,
        )

    def test_hierarchy_uses_canonical_session(self) -> None:
        old_h = self.old / f"e1_hierarchy_{self.machine}.csv"
        new_h = self.new / f"e1_hierarchy_{self.machine}.csv"
        old_h.write_text("", encoding="utf-8")
        new_h.write_text("", encoding="utf-8")
        os.utime(old_h, (1_000, 1_000))
        os.utime(new_h, (2_000, 2_000))
        (self.machine_dir / "canonical_session.txt").write_text(
            "s_old\n", encoding="utf-8"
        )
        self.assertEqual(
            hierarchy.pick_hierarchy_path(self.machine, self.data, None),
            old_h,
        )


if __name__ == "__main__":
    unittest.main()
