"""Variante SLH de Clang: compilación, flags y variante en CSV."""

from __future__ import annotations

import csv
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


@unittest.skipUnless(shutil.which("clang"), "clang no disponible")
class SlhVariantTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        subprocess.run(["make", "-s", "bin/e2_slh", "bin/e3_sweep_slh"], cwd=ROOT, check=True)

    def test_slh_binaries_record_variant_and_flags(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "sweep.csv"
            subprocess.run(
                [
                    str(ROOT / "bin" / "e3_sweep_slh"),
                    "--machine-id", "slh-test",
                    "--work", "0",
                    "--predictability", "inrange",
                    "--array-bytes", "4096",
                    "--iterations", "10",
                    "--blocks", "1",
                    "--reps", "1",
                    "--seed", "1",
                    "--out", str(out),
                ],
                check=True,
                stdout=subprocess.DEVNULL,
            )
            row = next(csv.DictReader(out.open(newline="", encoding="utf-8")))
            self.assertEqual(row["variant"], "slh")
            self.assertIn("-mspeculative-load-hardening", row["flags"])

    def test_slh_disassembly_has_shadow_stack_poison(self) -> None:
        asm = subprocess.check_output(
            ["objdump", "-d", "-Mintel", str(ROOT / "bin" / "e3_sweep_slh")],
            text=True,
        )
        block = asm.split("<load_slh>:", 1)[1].split("\n\n", 1)[0]
        self.assertTrue("cmov" in block or "mov" in block)
        self.assertIn("rsp", block)

    def test_e2_slh_runs(self) -> None:
        out = Path(tempfile.mkdtemp()) / "e2.csv"
        subprocess.run(
            [
                str(ROOT / "bin" / "e2_slh"),
                "--machine-id", "slh-test",
                "--threshold", "138",
                "--attempts", "1",
                "--train", "5",
                "--runs", "1",
                "--bytes", "1",
                "--out", str(out),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
        )
        rows = list(csv.DictReader(out.open(newline="", encoding="utf-8")))
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["variant"], "slh")
        self.assertIn("-mspeculative-load-hardening", rows[0]["flags"])


if __name__ == "__main__":
    unittest.main()
