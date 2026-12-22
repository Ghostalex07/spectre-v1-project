import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "analysis"))
import ampliacion  # noqa: E402


class TestAmpliacion(unittest.TestCase):
    def test_binom_pmf_sums_one(self):
        pmf = ampliacion.binom_pmf_list(1000, 0.2)
        self.assertEqual(len(pmf), 1001)
        self.assertAlmostEqual(sum(pmf), 1.0, places=6)

    def test_expected_success_separates_hit_and_noise(self):
        hits = [10.0] * 90 + [40.0] * 10
        misses = [40.0] * 95 + [80.0] * 5
        good = ampliacion.expected_success(hits, misses, 20, attempts=100)
        noisy = ampliacion.expected_success(hits, misses, 100, attempts=100)
        self.assertGreater(good, 0.5)
        self.assertLess(noisy, 0.01)

    def test_expected_success_impossible(self):
        hits = [100.0] * 100
        misses = [1.0] * 100
        self.assertLess(
            ampliacion.expected_success(hits, misses, 50, attempts=50), 1e-3
        )

    def test_md_table(self):
        text = ampliacion.md_table(["a", "b"], [[1, 2]])
        self.assertIn("| a | b |", text)
        self.assertIn("| 1 | 2 |", text)

    def test_phase_list_has_all(self):
        for n in [*range(1, 12), 13, 14, 15, 16, 17, 18, 19, 20, 23, 24, 25, 26, 27, 28, 29]:
            self.assertTrue(callable(getattr(ampliacion, f"phase{n}")))


if __name__ == "__main__":
    unittest.main()
