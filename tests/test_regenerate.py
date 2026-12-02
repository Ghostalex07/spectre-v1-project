"""Regeneración determinista de tablas y figuras."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))

import regenerate  # noqa: E402


class RegenerateTest(unittest.TestCase):
    def test_e3_sweep_command_contains_each_machine_once(self) -> None:
        command = regenerate.e3_sweep_command(["cpu_a", "cpu_b"])
        self.assertIsNotNone(command)
        assert command is not None
        self.assertEqual(sum(part.endswith("plot_e3_sweep.py") for part in command), 1)
        self.assertEqual(command.count("--machine-id"), 2)
        self.assertEqual(
            command[command.index("--machine-id") + 1],
            "cpu_a",
        )
        self.assertEqual(
            command[
                command.index("--machine-id", command.index("--machine-id") + 1) + 1
            ],
            "cpu_b",
        )

    def test_sweep_machines_only_returns_machines_with_csv(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp)
            session = data / "cpu_a" / "s1"
            session.mkdir(parents=True)
            (session / "e3_sweep_cpu_a_s1.csv").write_text(
                "machine_id,session_id\n", encoding="utf-8"
            )
            (data / "cpu_b" / "s1").mkdir(parents=True)
            self.assertEqual(
                regenerate.sweep_machines(["cpu_a", "cpu_b"], data_dir=data),
                ["cpu_a"],
            )

    def test_hierarchy_command_contains_all_machines_once(self) -> None:
        command = regenerate.hierarchy_command(["cpu_a", "cpu_b"])
        self.assertIsNotNone(command)
        assert command is not None
        self.assertEqual(
            sum(part.endswith("plot_e1_hierarchy.py") for part in command), 1
        )
        self.assertEqual(command.count("--machine-id"), 2)
        self.assertEqual(
            command[command.index("--machine-id") + 1],
            "cpu_a",
        )
        self.assertEqual(
            command[
                command.index("--machine-id", command.index("--machine-id") + 1) + 1
            ],
            "cpu_b",
        )

    def test_hierarchy_machines_only_returns_machines_with_csv(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp)
            session = data / "cpu_a" / "s1"
            session.mkdir(parents=True)
            (session / "e1_hierarchy_cpu_a.csv").write_text(
                "machine_id\n", encoding="utf-8"
            )
            (data / "cpu_b" / "s1").mkdir(parents=True)
            self.assertEqual(
                regenerate.hierarchy_machines(["cpu_a", "cpu_b"], data_dir=data),
                ["cpu_a"],
            )

    def test_main_runs_one_hierarchy_command_with_all_machines(self) -> None:
        calls: list[tuple[str, ...]] = []

        def fake_run(*args: str) -> None:
            calls.append(args)

        with mock.patch.object(
            regenerate, "discover_machines", return_value=["cpu_a", "cpu_b"]
        ):
            with mock.patch.object(
                regenerate, "e1_path", return_value=Path("/nonexistent/e1.csv")
            ):
                with mock.patch.object(
                    regenerate, "hierarchy_machines", return_value=["cpu_a", "cpu_b"]
                ):
                    with mock.patch.object(
                        regenerate, "e3_sweep_paths", return_value=[]
                    ):
                        with mock.patch.object(regenerate, "run", side_effect=fake_run):
                            regenerate.main()

        hierarchy_calls = [
            call for call in calls if "plot_e1_hierarchy.py" in " ".join(call)
        ]
        self.assertEqual(len(hierarchy_calls), 1)
        self.assertEqual(hierarchy_calls[0].count("--machine-id"), 2)

    def test_main_runs_compare_extended(self) -> None:
        calls: list[tuple[str, ...]] = []

        def fake_run(*args: str) -> None:
            calls.append(args)

        with mock.patch.object(regenerate, "discover_machines", return_value=["cpu_a"]):
            with mock.patch.object(
                regenerate, "e1_path", return_value=Path("/nonexistent/e1.csv")
            ):
                with mock.patch.object(
                    regenerate, "e1_hierarchy_paths", return_value=[]
                ):
                    with mock.patch.object(
                        regenerate, "e3_sweep_paths", return_value=[]
                    ):
                        with mock.patch.object(regenerate, "run", side_effect=fake_run):
                            regenerate.main()

        self.assertTrue(
            any("compare_extended.py" in " ".join(call) for call in calls),
            calls,
        )


if __name__ == "__main__":
    unittest.main()
