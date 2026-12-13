"""Tests for scripts/baton.py. Run from the repository root: python -m unittest discover -s tests"""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "baton.py"


def run(root, *args):
    return subprocess.run([sys.executable, str(SCRIPT), "--root", str(root), *args],
                          capture_output=True, text=True)


class BatonTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        for name in ("baton.json", "memory"):
            src = ROOT / name
            (shutil.copytree if src.is_dir() else shutil.copy)(src, self.tmp / name)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_template_passes(self):
        self.assertEqual(run(self.tmp, "check").returncode, 0)

    def test_token_is_caught(self):
        (self.tmp / "memory" / "feedback" / "feedback.md").write_text("token ghp_" + "a" * 36 + "\n")
        result = run(self.tmp, "check")
        self.assertEqual(result.returncode, 1)
        self.assertIn("GitHub token", result.stdout)

    def test_valid_card_number_is_caught(self):
        (self.tmp / "memory" / "world" / "people.md").write_text("4111 1111 1111 1111\n")
        self.assertEqual(run(self.tmp, "check").returncode, 1)

    def test_lease_blocks_second_agent(self):
        self.assertEqual(run(self.tmp, "lease", "claim", "nightly", "--agent", "a").returncode, 0)
        self.assertEqual(run(self.tmp, "lease", "claim", "nightly", "--agent", "b").returncode, 2)
        self.assertEqual(run(self.tmp, "lease", "release", "nightly", "--agent", "a").returncode, 0)
        self.assertEqual(run(self.tmp, "lease", "claim", "nightly", "--agent", "b").returncode, 0)

    def test_two_owners_flagged(self):
        jobs = self.tmp / "memory" / "jobs" / "JOBS.md"
        jobs.write_text(jobs.read_text() +
                        "| price-watch | Watch a price | claude | daily | verified | bought | | |\n"
                        "| price-watch | Watch a price | chatgpt | daily | verified | bought | | |\n")
        result = run(self.tmp, "check")
        self.assertEqual(result.returncode, 1)
        self.assertIn("more than one owner", result.stdout)

    def test_event_lane_layout(self):
        ev = self.tmp / "memory" / "events"
        (ev / "2026-12").mkdir(parents=True, exist_ok=True)
        good = '{"ts": "2026-12-13T22:00:00+08:00", "agent": "claude", "type": "job.run"}\n'
        (ev / "2026-12" / "claude.jsonl").write_text(good)
        self.assertNotIn("monthly folder", run(self.tmp, "check").stdout)
        (ev / "2026-12.jsonl").write_text(good)
        self.assertIn("monthly folder", run(self.tmp, "check").stdout)

    def test_bad_event_line_fails(self):
        ev = self.tmp / "memory" / "events" / "2026-12"
        ev.mkdir(parents=True, exist_ok=True)
        (ev / "claude.jsonl").write_text("not json\n")
        self.assertEqual(run(self.tmp, "check").returncode, 1)

    def test_status_lists_jobs_and_skips_expired_leases(self):
        leases = self.tmp / "memory" / "jobs" / "leases.json"
        leases.write_text(json.dumps({"leases": [
            {"job": "old-job", "agent": "a", "claimed": "2020-01-01T00:00:00+00:00", "until": "2020-01-01T02:00:00+00:00"}]}))
        out = run(self.tmp, "status").stdout
        self.assertIn("nightly-consolidation", out)
        self.assertNotIn("old-job", out)
        self.assertIn("1 expired", out)

    def test_roles_name_registered_agents(self):
        manifest = json.loads((self.tmp / "baton.json").read_text())
        manifest["agents"] = [{"id": "claude", "status": "active"}]
        (self.tmp / "baton.json").write_text(json.dumps(manifest))
        (self.tmp / "memory" / "agents" / "claude.md").write_text("# Agent ledger: claude\n")
        roles = self.tmp / "memory" / "agents" / "ROLES.md"
        roles.write_text(roles.read_text().replace("| | | | |", "| claude | coding tasks | | 2026-12-13 |\n| dots | travel | | 2026-12-13 |"))
        result = run(self.tmp, "check")
        self.assertIn("unregistered agent 'dots'", result.stdout)
        self.assertNotIn("unregistered agent 'claude'", result.stdout)
        self.assertIn("coding tasks", run(self.tmp, "status").stdout)

    def test_new_day_creates_lane(self):
        run(self.tmp, "new-day", "--agent", "claude")
        self.assertTrue(list((self.tmp / "memory" / "journal").glob("*/claude.md")))


if __name__ == "__main__":
    unittest.main()
