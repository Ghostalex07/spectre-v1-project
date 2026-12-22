import csv
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BIN = ROOT / "bin" / "e2_baseline"


class ChannelsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run(["make", "-s", "bin/e2_baseline"], cwd=ROOT, check=True)

    def test_invalid_channel(self):
        r = subprocess.run(
            [str(BIN), "--threshold", "100", "--channel", "bogus"],
            capture_output=True, text=True,
        )
        self.assertEqual(r.returncode, 2)

    def test_calibrate_flushflush(self):
        r = subprocess.run(
            [str(BIN), "--channel", "flushflush", "--calibrate"],
            capture_output=True, text=True, check=True,
        )
        self.assertIn("cold_median=", r.stdout)
        self.assertIn("warm_median=", r.stdout)

    def test_flushflush_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "ff.csv"
            subprocess.run(
                [str(BIN), "--threshold", "200", "--attempts", "1",
                 "--runs", "1", "--bytes", "1", "--channel", "flushflush",
                 "--out", str(out)],
                cwd=ROOT, check=True, stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            with open(out, newline="", encoding="utf-8") as h:
                rows = list(csv.DictReader(h))
            self.assertEqual(len(rows), 1)
            self.assertIn("success", rows[0])


if __name__ == "__main__":
    unittest.main()
