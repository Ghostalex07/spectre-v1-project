"""Pruebas de la lectura sin privilegios del bit LFENCE de CPUID."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CpuidLfenceTest(unittest.TestCase):
    def setUp(self) -> None:
        self.binary = ROOT / "bin" / "cpuid_lfence"
        if not self.binary.is_file():
            self.skipTest("bin/cpuid_lfence no está compilado")

    def _run(self) -> dict[str, str]:
        output = subprocess.check_output([str(self.binary)], text=True)
        fields: dict[str, str] = {}
        for line in output.splitlines():
            if ": " in line:
                key, value = line.split(": ", 1)
                fields[key.strip()] = value.strip()
        return fields

    def test_reports_supported_leaf_and_bit(self) -> None:
        fields = self._run()
        self.assertIn("cpuid_leaf_80000000_max", fields)
        self.assertIn("leaf_80000021_supported", fields)
        self.assertIn("lfence_always_serializing", fields)
        if fields["leaf_80000021_supported"] == "yes":
            self.assertIn(fields["lfence_always_serializing"], {"0", "1"})
            eax = int(fields["eax_80000021"], 16)
            self.assertEqual(fields["lfence_always_serializing"], str((eax >> 2) & 1))
        else:
            self.assertEqual(fields["lfence_always_serializing"], "no-disponible")

    def test_help_exits_zero(self) -> None:
        result = subprocess.run(
            [str(self.binary), "--help"], capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("uso:", result.stderr)


if __name__ == "__main__":
    unittest.main()
