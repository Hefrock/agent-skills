#!/usr/bin/env python3
"""Tests for check_version_bump.py: pure logic plus a real temp git repo."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_version_bump as cvb  # noqa: E402


class Logic(unittest.TestCase):
    def test_non_skill_change_needs_no_bump(self):
        self.assertTrue(cvb.evaluate(["README.md", ".github/x.py"], "0.1.0", "0.1.0")[0])

    def test_examples_and_tests_are_exempt(self):
        files = ["skills/a/examples/run1/out.md", "skills/a/scripts/test_x.py"]
        self.assertTrue(cvb.evaluate(files, "0.1.0", "0.1.0")[0])

    def test_skill_change_without_bump_fails(self):
        for f in ["skills/a/SKILL.md", "skills/a/assets/journal.md", "skills/a/scripts/run.py",
                  "skills/a/references/r.md", "skills/a/agents/x.md"]:
            self.assertFalse(cvb.evaluate([f], "0.1.0", "0.1.0")[0], f)

    def test_skill_change_with_bump_passes(self):
        self.assertTrue(cvb.evaluate(["skills/a/SKILL.md"], "0.28.9", "0.28.10")[0])

    def test_downgrade_fails(self):
        self.assertFalse(cvb.evaluate(["skills/a/SKILL.md"], "0.2.0", "0.1.9")[0])

    def test_bad_head_version_fails(self):
        self.assertFalse(cvb.evaluate(["skills/a/SKILL.md"], "0.1.0", "banana")[0])


class RealGit(unittest.TestCase):
    def run_in(self, repo, *cmd):
        return subprocess.run(cmd, cwd=repo, check=True, capture_output=True, text=True)

    def make_repo(self, tmp):
        r = Path(tmp)
        self.run_in(r, "git", "init", "-q", "-b", "main")
        self.run_in(r, "git", "config", "user.email", "t@t")
        self.run_in(r, "git", "config", "user.name", "t")
        (r / ".claude-plugin").mkdir()
        (r / ".claude-plugin/marketplace.json").write_text(json.dumps({"metadata": {"version": "1.0.0"}}))
        (r / "skills/a").mkdir(parents=True)
        (r / "skills/a/SKILL.md").write_text("v1")
        self.run_in(r, "git", "add", "-A")
        self.run_in(r, "git", "commit", "-q", "-m", "base")
        self.run_in(r, "git", "checkout", "-q", "-b", "feature")
        return r

    def check(self, repo):
        return subprocess.run([sys.executable, str(HERE / "check_version_bump.py"), "main"],
                              cwd=repo, capture_output=True, text=True)

    def test_end_to_end(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = self.make_repo(tmp)
            (r / "skills/a/SKILL.md").write_text("v2")
            self.run_in(r, "git", "commit", "-qam", "change skill")
            res = self.check(r)
            self.assertEqual(res.returncode, 1, res.stdout + res.stderr)  # must be able to fail
            (r / ".claude-plugin/marketplace.json").write_text(json.dumps({"metadata": {"version": "1.0.1"}}))
            self.run_in(r, "git", "commit", "-qam", "bump")
            res = self.check(r)
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

    def test_missing_base_fails_loudly(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = self.make_repo(tmp)
            res = subprocess.run([sys.executable, str(HERE / "check_version_bump.py"), "nope"],
                                 cwd=r, capture_output=True, text=True)
            self.assertEqual(res.returncode, 1)
            self.assertIn("NOT run", res.stdout)


if __name__ == "__main__":
    unittest.main()
