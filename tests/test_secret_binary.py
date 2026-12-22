import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BIN = ROOT / "bin" / "e2_baseline"
ASCII_HEX = b"Spectre V1 test secret 0123456789ABCDEF!".hex()


class SecretBinaryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run(["make", "-s", "bin/e2_baseline"], cwd=ROOT, check=True)

    def test_ascii_print_secret(self):
        out = subprocess.check_output(
            [str(BIN), "--print-secret"], text=True
        ).strip()
        self.assertEqual(out, ASCII_HEX)

    def test_random_print_secret_is_deterministic_and_changes(self):
        a = subprocess.check_output(
            [str(BIN), "--print-secret", "--secret", "random",
             "--secret-seed", "1"], text=True
        ).strip()
        b = subprocess.check_output(
            [str(BIN), "--print-secret", "--secret", "random",
             "--secret-seed", "1"], text=True
        ).strip()
        c = subprocess.check_output(
            [str(BIN), "--print-secret", "--secret", "random",
             "--secret-seed", "2"], text=True
        ).strip()
        self.assertEqual(len(a), 80)
        self.assertEqual(a, b)
        self.assertNotEqual(a, c)
        self.assertNotEqual(a, ASCII_HEX)
        self.assertTrue(all(ch in "0123456789abcdef" for ch in a))

    def test_random_secret_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "e2.csv"
            r = subprocess.run(
                [str(BIN), "--machine-id", "test", "--threshold", "138",
                 "--attempts", "1", "--runs", "1", "--bytes", "1",
                 "--secret", "random", "--secret-seed", "7",
                 "--out", str(out)],
                cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
            self.assertEqual(r.returncode, 0)
            lines = out.read_text().splitlines()
            self.assertEqual(len(lines), 2)
            self.assertIn("baseline", lines[1])

    def test_invalid_secret_mode_fails(self):
        r = subprocess.run(
            [str(BIN), "--threshold", "138", "--secret", "nope"],
            cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()
