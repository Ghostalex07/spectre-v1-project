import csv
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))
import plot_e1_assoc  # noqa: E402


def make_rows(level: str, medians: dict[int, float], reps: int = 5):
    rows = []
    for ways, value in medians.items():
        for rep in range(reps):
            rows.append({
                "level": level, "ways": str(ways), "repetition": str(rep),
                "cycles_per_load": str(value + (0.01 * rep)),
            })
    return rows


class AssocDetectionTest(unittest.TestCase):
    def test_l1_jump_returns_eight(self):
        med = {w: 4.0 for w in range(1, 9)}
        med.update({w: 12.0 for w in range(9, 17)})
        self.assertEqual(plot_e1_assoc.detect_associativity(make_rows("L1", med))["L1"], 8)

    def test_l2_jump_returns_eight(self):
        med = {w: 6.0 for w in range(1, 9)}
        med.update({w: 29.0 for w in range(9, 17)})
        self.assertEqual(plot_e1_assoc.detect_associativity(make_rows("L2", med))["L2"], 8)

    def test_l3_flat_is_none(self):
        med = {w: 5.0 for w in range(1, 33)}
        self.assertIsNone(plot_e1_assoc.detect_associativity(make_rows("L3", med))["L3"])

    def test_small_change_does_not_trigger(self):
        med = {w: 5.0 for w in range(1, 17)}
        med[9] = 6.0  # ratio 1.2 < 1.5 and delta 1.0 < 2.0
        self.assertIsNone(plot_e1_assoc.detect_associativity(make_rows("L1", med))["L1"])

    def test_detects_l3_at_sixteen(self):
        med = {w: 10.0 for w in range(1, 17)}
        med.update({w: 60.0 for w in range(17, 25)})
        self.assertEqual(plot_e1_assoc.detect_associativity(make_rows("L3", med))["L3"], 16)

    def test_csv_parsing(self):
        med = {w: 2.0 for w in range(1, 9)}
        med.update({w: 8.0 for w in range(9, 13)})
        rows = make_rows("L1", med, reps=2)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "assoc.csv"
            with open(path, "w", newline="", encoding="utf-8") as fh:
                w = csv.DictWriter(fh, fieldnames=["level", "ways", "repetition", "cycles_per_load"])
                w.writeheader()
                w.writerows(rows)
            self.assertEqual(plot_e1_assoc.associativity_from_csv(path), {"L1": 8})


    def test_l3_ignores_lower_level_jump(self):
        med = {w: 4.0 for w in range(1, 9)}
        med.update({w: 12.0 for w in range(9, 33)})
        rows = make_rows("L3", med)
        self.assertIsNone(plot_e1_assoc.detect_associativity(rows)["L3"])

    def test_isolated_spike_does_not_trigger(self):
        med = {w: 5.0 for w in range(1, 31)}
        med[31] = 9.0
        med[32] = 5.0
        rows = make_rows("L3", med)
        self.assertIsNone(plot_e1_assoc.detect_associativity(rows)["L3"])


if __name__ == "__main__":
    unittest.main()
