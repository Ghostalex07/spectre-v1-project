import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))
import build_dashboard


class DashboardTest(unittest.TestCase):
    def test_dashboard_self_contained(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "dashboard.html"
            build_dashboard.build(out)
            text = out.read_text(encoding="utf-8")
            self.assertIn("<!doctype html>", text)
            self.assertIn("data:image/png;base64,", text)
            self.assertIn("Ataque E2", text)
            self.assertNotIn("http://", text)
            self.assertNotIn("https://", text)
            self.assertIn("showTab(", text)


if __name__ == "__main__":
    unittest.main()
