import csv
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class StrideTest(unittest.TestCase):
    def test_stride_csv(self):
        subprocess.run(["make", "-s", "bin/e1_stride"], cwd=ROOT, check=True)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "stride.csv"
            subprocess.run(
                [
                    str(ROOT / "bin" / "e1_stride"),
                    "--machine-id", "test",
                    "--array-bytes", "65536",
                    "--stride", "64",
                    "--hops", "1000",
                    "--reps", "1",
                    "--out", str(out),
                ],
                check=True,
                stdout=subprocess.DEVNULL,
            )
            with open(out, newline="", encoding="utf-8") as h:
                rows = list(csv.DictReader(h))
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["stride_bytes"], "64")
            self.assertGreater(float(rows[0]["cycles_per_access"]), 0)


if __name__ == "__main__":
    unittest.main()
