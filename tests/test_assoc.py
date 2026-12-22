import csv
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

EXPECTED_PREFIX = [
    "machine_id", "cpu", "family", "model", "stepping", "microcode",
    "kernel", "gcc", "flags", "session_id", "timestamp", "level",
    "stride_bytes", "ways", "hops", "repetition", "total_cycles",
    "cycles_per_load", "pinned_cpu", "hugepage", "anon_hugepages_kb",
]


class AssocTest(unittest.TestCase):
    def test_assoc_csv(self):
        subprocess.run(["make", "-s", "bin/e1_assoc"], cwd=ROOT, check=True)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "assoc.csv"
            subprocess.run(
                [str(ROOT / "bin" / "e1_assoc"), "--level", "L1", "--max-ways", "4",
                 "--hops", "1000", "--reps", "2", "--warmup", "100", "--out", str(out)],
                check=True, stdout=subprocess.DEVNULL)
            with open(out, newline="", encoding="utf-8") as fh:
                reader = csv.DictReader(fh)
                self.assertEqual(reader.fieldnames, EXPECTED_PREFIX)
                rows = list(reader)
            self.assertEqual(len(rows), 8)
            self.assertEqual(sorted({int(r["ways"]) for r in rows}), [1, 2, 3, 4])
            self.assertTrue(all(r["level"] == "L1" for r in rows))
            self.assertTrue(all(float(r["cycles_per_load"]) > 0 for r in rows))
            self.assertTrue(all(r["hugepage"] == "none" for r in rows))


if __name__ == "__main__":
    unittest.main()
