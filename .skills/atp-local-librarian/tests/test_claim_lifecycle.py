from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).parents[1] / "scripts" / "atp_local_librarian.py"


def node(title: str, status: str, **runtime: object) -> dict[str, object]:
    return {
        "title": title,
        "instruction": f"Complete {title}.",
        "dependencies": [],
        "status": status,
        **runtime,
    }


class ClaimLifecycleTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.plan = Path(self.temp_dir.name) / "plan.atp.json"

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def write_graph(self, nodes: dict[str, object]) -> None:
        self.plan.write_text(
            json.dumps(
                {"meta": {"project_status": "ACTIVE"}, "nodes": nodes}, indent=2
            )
            + "\n"
        )

    def run_cli(self, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            check=check,
            capture_output=True,
            text=True,
        )

    def read_graph(self) -> dict[str, object]:
        return json.loads(self.plan.read_text())

    def test_claim_does_not_expire_or_move_to_different_work(self) -> None:
        self.write_graph(
            {
                "T31_ready": node("earlier ready work", "READY"),
                "T48_active": node(
                    "active work",
                    "CLAIMED",
                    worker_id="LUNA-T48",
                    lease_expires_at="2000-01-01T00:00:00+00:00",
                ),
            }
        )

        result = self.run_cli(
            "atp-claim-task",
            "--plan-path",
            str(self.plan),
            "--agent-id",
            "LUNA-T48",
        )

        self.assertIn("TASK ASSIGNED: T48_active", result.stdout)
        graph = self.read_graph()
        self.assertEqual(graph["nodes"]["T48_active"]["status"], "CLAIMED")
        self.assertEqual(graph["nodes"]["T48_active"]["worker_id"], "LUNA-T48")
        self.assertNotIn("lease_expires_at", graph["nodes"]["T48_active"])
        self.assertEqual(graph["nodes"]["T31_ready"]["status"], "READY")

    def test_other_agent_cannot_steal_claimed_work(self) -> None:
        self.write_graph(
            {
                "T48_active": node(
                    "active work",
                    "CLAIMED",
                    worker_id="LUNA-T48",
                    lease_expires_at="2000-01-01T00:00:00+00:00",
                )
            }
        )

        result = self.run_cli(
            "atp-claim-task",
            "--plan-path",
            str(self.plan),
            "--agent-id",
            "LUNA-OTHER",
        )

        self.assertIn("NO_TASKS_AVAILABLE", result.stdout)
        graph = self.read_graph()
        self.assertEqual(graph["nodes"]["T48_active"]["status"], "CLAIMED")
        self.assertEqual(graph["nodes"]["T48_active"]["worker_id"], "LUNA-T48")

    def test_stopped_runner_claim_releases_to_ready(self) -> None:
        self.write_graph(
            {"T48_active": node("active work", "CLAIMED", worker_id="LUNA-T48")}
        )

        result = self.run_cli(
            "atp-release-claim",
            "--plan-path",
            str(self.plan),
            "--node-id",
            "T48_active",
            "--agent-id",
            "LUNA-T48",
            "--reason",
            "Runner stopped before completion.",
        )

        self.assertIn("Claim released: T48_active is READY", result.stdout)
        graph = self.read_graph()
        self.assertEqual(graph["nodes"]["T48_active"]["status"], "READY")
        self.assertNotIn("worker_id", graph["nodes"]["T48_active"])
        self.assertEqual(
            graph["nodes"]["T48_active"]["release_reason"],
            "Runner stopped before completion.",
        )

    def test_release_rejects_the_wrong_owner(self) -> None:
        self.write_graph(
            {"T48_active": node("active work", "CLAIMED", worker_id="LUNA-T48")}
        )

        result = self.run_cli(
            "atp-release-claim",
            "--plan-path",
            str(self.plan),
            "--node-id",
            "T48_active",
            "--agent-id",
            "LUNA-OTHER",
            "--reason",
            "Wrong owner attempt.",
            check=False,
        )

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("owned by LUNA-T48, not LUNA-OTHER", result.stderr)


if __name__ == "__main__":
    unittest.main()
