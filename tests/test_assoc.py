import csv
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class AssocTest(unittest.TestCase):
    def test_assoc_csv(self):
        subprocess.run(["make", "-s", "bin/e1_assoc"], cwd=ROOT, check=True)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "assoc.csv"
            subprocess.run([str(ROOT / "bin" / "e1_assoc"), "--level", "L1", "--max-ways", "4", "--reps", "2", "--out", str(out)], check=True, stdout=subprocess.DEVNULL)
            rows = list(csv.DictReader(out.open()))
            self.assertEqual(len(rows), 8)
            self.assertEqual(rows[0]["level"], "L1")
            self.assertTrue(all(int(r["probe_cycles"]) > 0 for r in rows))

if __name__ == "__main__":
    unittest.main()
