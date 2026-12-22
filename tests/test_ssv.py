import csv
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SsvTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run(["make", "-s", "bin/e2_ssv", "bin/e3_sweep_ssv"], cwd=ROOT, check=True)

    def test_e3_sweep_ssv_csv(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "ssv.csv"
            subprocess.run([
                str(ROOT / "bin" / "e3_sweep_ssv"),
                "--machine-id", "test", "--work", "0", "--predictability", "inrange",
                "--array-bytes", "4096", "--iterations", "10", "--blocks", "1",
                "--reps", "1", "--seed", "1", "--out", str(out),
            ], check=True, stdout=subprocess.DEVNULL)
            with open(out, newline="", encoding="utf-8") as h:
                rows = list(csv.DictReader(h))
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["variant"], "ssv")
            self.assertIn("-fno-if-conversion", rows[0]["flags"])

    def test_ssv_assembly_has_lfence(self):
        asm = subprocess.check_output(
            ["objdump", "-d", "-Mintel", str(ROOT / "bin" / "e3_sweep_ssv")], text=True
        )
        self.assertIn("<load_ssv>:", asm)
        body = asm.split("<load_ssv>:", 1)[1].split("\n\n", 1)[0]
        self.assertIn("lfence", body)

    def test_e2_ssv_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "e2.csv"
            subprocess.run([
                str(ROOT / "bin" / "e2_ssv"), "--machine-id", "test", "--threshold", "138",
                "--attempts", "1", "--train", "5", "--runs", "1", "--bytes", "1",
                "--out", str(out),
            ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            with open(out, newline="", encoding="utf-8") as h:
                row = next(csv.DictReader(h))
            self.assertEqual(row["variant"], "ssv")


if __name__ == "__main__":
    unittest.main()
