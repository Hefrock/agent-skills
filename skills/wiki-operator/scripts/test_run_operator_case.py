#!/usr/bin/env python3
"""Tests for the parsing helpers in run_operator_case.py (stdlib unittest).

The runner itself shells out to a model and is not tested here; only the
functions that turn its stream into a trajectory and decide isolation are.
"""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_operator_case as r  # noqa: E402


def ev(**kw):
    return json.dumps(kw)


INIT = ev(type="system", subtype="init", mcp_servers=[{"name": "obsidian-vault", "status": "connected"}])
SEARCH = ev(type="assistant", message={"content": [
    {"type": "text", "text": "looking"},
    {"type": "tool_use", "name": "mcp__obsidian-vault__search_notes", "input": {"query": "x"}}]})
SKILL = ev(type="assistant", message={"content": [{"type": "tool_use", "name": "Skill", "input": {"skill": "w"}}]})
RESULT = ev(type="result", result="done")


class ParseStream(unittest.TestCase):
    def test_extracts_tools_servers_and_final_text(self):
        traj, servers, final = r.parse_stream([INIT, SKILL, SEARCH, RESULT])
        self.assertEqual([c["tool"] for c in traj], ["Skill", "search_notes"])
        self.assertEqual(traj[1]["args"], {"query": "x"})
        self.assertEqual(servers[0]["name"], "obsidian-vault")
        self.assertEqual(final, "done")

    def test_skips_blank_and_malformed_lines(self):
        traj, _, _ = r.parse_stream(["", "not json", SEARCH])
        self.assertEqual(len(traj), 1)

    def test_text_blocks_are_not_tool_calls(self):
        traj, _, _ = r.parse_stream([ev(type="assistant", message={"content": [{"type": "text", "text": "hi"}]})])
        self.assertEqual(traj, [])


class Isolation(unittest.TestCase):
    def test_only_fixture_server_is_isolated(self):
        self.assertTrue(r.isolated([{"name": "obsidian-vault"}]))

    def test_extra_server_is_not_isolated(self):
        self.assertFalse(r.isolated([{"name": "obsidian-vault"}, {"name": "other"}]))

    def test_missing_or_empty_is_not_isolated(self):
        self.assertFalse(r.isolated(None))
        self.assertFalse(r.isolated([]))

    def test_wrong_single_server_is_not_isolated(self):
        self.assertFalse(r.isolated([{"name": "something-else"}]))


if __name__ == "__main__":
    unittest.main()
