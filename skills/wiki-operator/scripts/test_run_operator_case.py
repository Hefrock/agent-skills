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
        got = r.parse_stream([INIT, SKILL, SEARCH, RESULT])
        self.assertEqual([c["tool"] for c in got["trajectory"]], ["Skill", "search_notes"])
        self.assertEqual(got["trajectory"][1]["args"], {"query": "x"})
        self.assertEqual(got["mcp_servers"][0]["name"], "obsidian-vault")
        self.assertEqual(got["final"], "done")

    def test_skips_blank_and_malformed_lines(self):
        self.assertEqual(len(r.parse_stream(["", "not json", SEARCH])["trajectory"]), 1)

    def test_text_blocks_are_not_tool_calls(self):
        got = r.parse_stream([ev(type="assistant", message={"content": [{"type": "text", "text": "hi"}]})])
        self.assertEqual(got["trajectory"], [])

    def test_cost_duration_model_and_session(self):
        init = ev(type="system", subtype="init", model="m1", session_id="s1", mcp_servers=[], plugins=[])
        res = ev(type="result", result="ok", total_cost_usd=0.125, duration_ms=2500, session_id="s1")
        got = r.parse_stream([init, res])
        self.assertEqual((got["model"], got["session_id"], got["cost_usd"], got["duration_ms"]), ("m1", "s1", 0.125, 2500))

    def test_multiple_result_events_sum(self):
        res = ev(type="result", result="a", total_cost_usd=0.1, duration_ms=1000)
        got = r.parse_stream([res, res])
        self.assertAlmostEqual(got["cost_usd"], 0.2)
        self.assertEqual(got["duration_ms"], 2000)


class RepoSkillLoaded(unittest.TestCase):
    def test_inline_plugin_counts(self):
        self.assertTrue(r.repo_skill_loaded([{"name": "wiki-operator", "source": "wiki-operator@inline"}]))

    def test_installed_copy_does_not_count(self):
        self.assertFalse(r.repo_skill_loaded([{"name": "wiki-operator", "source": "wiki-operator@hefrock-agent-skills"}]))

    def test_missing_does_not_count(self):
        self.assertFalse(r.repo_skill_loaded(None))
        self.assertFalse(r.repo_skill_loaded([{"name": "other", "source": "other@inline"}]))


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
