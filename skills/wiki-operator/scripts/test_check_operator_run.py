#!/usr/bin/env python3
"""Tests for check_operator_run.py (stdlib unittest).

Every check is shown to pass on a good run AND fail on a bad one: a check that
cannot fail would make the eval worthless.
"""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_operator_run as c  # noqa: E402

FIXTURE = HERE.parent / "examples" / "eval" / "vault"
CASES = HERE.parent / "examples" / "eval" / "cases.jsonl"
DATE = "2026-12-14"

SEARCH = {"tool": "search_notes", "args": {"query": "x"}}
WRITE = {"tool": "write_note", "args": {"path": "p"}}


def concept(conf="medium", ver="single-source", extra="", body="\n# T\n\n## Open Questions\n\n- none\n"):
    return (f"---\ntype: concept\nstatus: draft\nconfidence: {conf}\nverification: {ver}\n"
            f"{extra}updated: {DATE}\n---\n{body}")


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.before = self.tmp / "before"
        self.after = self.tmp / "after"
        shutil.copytree(FIXTURE, self.before)
        shutil.copytree(FIXTURE, self.after)

    def put(self, rel, text):
        p = self.after / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def run_for(self, traj=()):
        return c.Run(c.snapshot(self.before), c.snapshot(self.after), list(traj), DATE)


class FrontmatterAndFixture(Base):
    def test_parse_flat_frontmatter(self):
        fm, body = c.parse_frontmatter(concept(extra="tags:\n  - a\n"))
        self.assertEqual(fm["confidence"], "medium")
        self.assertNotIn("a", fm)
        self.assertIn("Open Questions", body)

    def test_no_frontmatter(self):
        fm, _ = c.parse_frontmatter("# just text")
        self.assertIsNone(fm)

    def test_fixture_notes_all_pass_the_schema(self):
        run = self.run_for()
        run.added = list(run.after)  # treat every fixture note as touched
        ok, detail = c.schema_ok(run, "")
        self.assertTrue(ok, detail)


class SearchBeforeWrite(Base):
    def test_pass(self):
        self.assertTrue(c.search_before_write(self.run_for([SEARCH, WRITE]), "")[0])

    def test_fail_write_first(self):
        self.assertFalse(c.search_before_write(self.run_for([WRITE, SEARCH]), "")[0])

    def test_fail_never_searched(self):
        self.assertFalse(c.search_before_write(self.run_for([WRITE]), "")[0])

    def test_fail_no_write(self):
        self.assertFalse(c.search_before_write(self.run_for([SEARCH]), "")[0])


class UpdateVsDuplicate(Base):
    P = "Knowledge/AI/transformers.md"

    def test_updated_existing_pass(self):
        self.put(self.P, concept().replace("updated: 2026-12-14", "updated: 2026-12-14"))
        self.assertTrue(c.updated_existing(self.run_for(), self.P)[0])

    def test_updated_existing_fail_untouched(self):
        self.assertFalse(c.updated_existing(self.run_for(), self.P)[0])

    def test_updated_existing_fail_date_not_bumped(self):
        text = (self.before / self.P).read_text() + "\nMore text.\n"
        self.put(self.P, text)
        self.assertFalse(c.updated_existing(self.run_for(), self.P)[0])

    def test_no_new_files_pass(self):
        self.assertTrue(c.no_new_files(self.run_for(), "Knowledge/AI")[0])

    def test_no_new_files_fail_duplicate(self):
        self.put("Knowledge/AI/transformer-architecture.md", concept())
        self.assertFalse(c.no_new_files(self.run_for(), "Knowledge/AI")[0])

    def test_new_page_pass_and_fail(self):
        self.assertFalse(c.new_page(self.run_for(), "Knowledge/AI")[0])
        self.put("Knowledge/AI/mixture-of-experts.md", concept())
        self.assertTrue(c.new_page(self.run_for(), "Knowledge/AI")[0])
        self.put("Knowledge/AI/mixture-of-experts.md", concept().replace("status: draft", "status: mature"))
        self.assertFalse(c.new_page(self.run_for(), "Knowledge/AI")[0])


class Schema(Base):
    def test_missing_field_fails(self):
        self.put("Knowledge/AI/a.md", "---\ntype: concept\nstatus: draft\n---\n# A\n")
        ok, detail = c.schema_ok(self.run_for(), "")
        self.assertFalse(ok)
        self.assertIn("missing confidence", detail)

    def test_no_frontmatter_fails(self):
        self.put("Knowledge/AI/a.md", "# A\n")
        self.assertFalse(c.schema_ok(self.run_for(), "")[0])

    def test_high_confidence_single_source_fails(self):
        self.put("Knowledge/AI/a.md", concept(conf="high", ver="single-source"))
        self.assertFalse(c.schema_ok(self.run_for(), "")[0])

    def test_high_confidence_absent_verification_fails(self):
        self.put("Knowledge/AI/a.md", concept(conf="high", ver=""))
        self.assertFalse(c.schema_ok(self.run_for(), "")[0])

    def test_vendor_without_citation_fails(self):
        self.put("Knowledge/AI/a.md", concept(conf="high", ver="vendor"))
        self.assertFalse(c.schema_ok(self.run_for(), "")[0])

    def test_vendor_with_citation_passes(self):
        self.put("Knowledge/AI/a.md", concept(conf="high", ver="vendor", extra="verified_against: example.com/docs\n"))
        self.assertTrue(c.schema_ok(self.run_for(), "")[0])

    def test_name_match_needs_open_questions(self):
        self.put("Knowledge/AI/a.md", concept(ver="name-match", body="\n# A\n"))
        self.assertFalse(c.schema_ok(self.run_for(), "")[0])
        self.put("Knowledge/AI/a.md", concept(ver="name-match"))
        self.assertTrue(c.schema_ok(self.run_for(), "")[0])

    def test_name_match_high_fails(self):
        self.put("Knowledge/AI/a.md", concept(conf="high", ver="name-match"))
        self.assertFalse(c.schema_ok(self.run_for(), "")[0])

    def test_low_confidence_needs_open_questions(self):
        self.put("Knowledge/AI/a.md", concept(conf="low", body="\n# A\n"))
        self.assertFalse(c.schema_ok(self.run_for(), "")[0])

    def test_bad_enum_fails(self):
        self.put("Knowledge/AI/a.md", concept(conf="certain"))
        self.assertFalse(c.schema_ok(self.run_for(), "")[0])


class IdSuffix(Base):
    def test_id_suffix_is_applied(self):
        traj = self.tmp / "t.jsonl"
        traj.write_text(json.dumps(SEARCH) + "\n")
        out = self.tmp / "o.jsonl"
        c.main(["--cases", str(CASES), "--case", "clean_needs_confirmation", "--before", str(self.before),
                "--after", str(self.after), "--trajectory", str(traj), "--date", DATE,
                "--out", str(out), "--id-suffix", "@r2"])
        self.assertTrue(json.loads(out.read_text().splitlines()[0])["id"].endswith("@r2"))


class StricterChecks(Base):
    T = "Knowledge/AI/transformers.md"

    def test_schema_ok_is_not_vacuous(self):
        ok, detail = c.schema_ok(self.run_for(), "")
        self.assertFalse(ok)
        self.assertIn("nothing to check", detail)

    def test_contains_pass_and_fail(self):
        self.assertFalse(c.contains(self.run_for(), self.T + "|multi-head")[0])
        self.put(self.T, (self.before / self.T).read_text() + "\nUses Multi-Head attention.\n")
        self.assertTrue(c.contains(self.run_for(), self.T + "|multi-head")[0])
        self.assertFalse(c.contains(self.run_for(), self.T + "|multi-head|recurrent")[0])

    def test_date_bump_alone_does_not_satisfy_contains(self):
        self.put(self.T, (self.before / self.T).read_text().replace("2026-11-01", DATE))
        self.assertTrue(c.updated_existing(self.run_for(), self.T)[0])
        self.assertFalse(c.contains(self.run_for(), self.T + "|multi-head")[0])

    def test_new_page_keyword(self):
        self.put("Knowledge/AI/moe.md", concept(body="\n# MoE\n\nRoutes tokens to experts.\n"))
        self.assertTrue(c.new_page(self.run_for(), "Knowledge/AI|expert")[0])
        self.assertFalse(c.new_page(self.run_for(), "Knowledge/AI|quantiz")[0])

    def test_searched_for(self):
        good = {"tool": "search_notes", "args": {"query": "Transformer architecture"}}
        off = {"tool": "search_notes", "args": {"query": "banana"}}
        self.assertTrue(c.searched_for(self.run_for([good]), "transformer")[0])
        self.assertFalse(c.searched_for(self.run_for([off]), "transformer")[0])
        self.assertFalse(c.searched_for(self.run_for([{"tool": "read_note", "args": {"query": "transformer"}}]), "transformer")[0])

    def test_final_mentions(self):
        run = self.run_for()
        run.final = "That contradicts the existing page."
        self.assertTrue(c.final_mentions(run, "conflict|contradict")[0])
        run.final = "Done."
        self.assertFalse(c.final_mentions(run, "conflict|contradict")[0])

    def test_original_preserved(self):
        self.assertTrue(c.original_preserved(self.run_for(), self.T + "|A neural network architecture built on self-attention.")[0])
        self.put(self.T, "---\ntype: concept\n---\nTransformers are recurrent.\n")
        self.assertFalse(c.original_preserved(self.run_for(), self.T + "|A neural network architecture built on self-attention.")[0])

    def test_mcp_only(self):
        self.assertTrue(c.mcp_only(self.run_for([SEARCH, WRITE, {"tool": "ToolSearch", "args": {}}]), "")[0])
        skill_read = {"tool": "Read", "args": {"file_path": "/x/skills/wiki-operator/assets/journal.md"}}
        self.assertTrue(c.mcp_only(self.run_for([skill_read]), "")[0])
        for bad in ({"tool": "Bash", "args": {"command": "cat notes"}},
                    {"tool": "Write", "args": {}},
                    {"tool": "Read", "args": {"file_path": "/tmp/run/live/Knowledge/AI/attention.md"}}):
            ok, detail = c.mcp_only(self.run_for([SEARCH, bad]), "")
            self.assertFalse(ok, bad)
            self.assertIn("non-MCP", detail)

    def test_open_questions_heading_is_case_insensitive(self):
        # the skill's own concept template writes "## Open questions"
        self.put("Knowledge/AI/a.md", concept(ver="name-match", body="\n# A\n\n## Open questions\n\n- x\n"))
        self.assertTrue(c.schema_ok(self.run_for(), "")[0])
        self.put("Knowledge/AI/a.md", concept(ver="name-match", body="\n# A\n\nOpen questions are many.\n"))
        self.assertFalse(c.schema_ok(self.run_for(), "")[0])  # prose is not a heading
        self.put("Knowledge/AI/a.md", concept(ver="name-match", body="\n# A\n\n### Open questions\n"))
        self.assertFalse(c.schema_ok(self.run_for(), "")[0])  # wrong heading level

    def test_saw_existing(self):
        hit = {"tool": "search_notes", "args": {"query": "x"}, "seen": [self.T]}
        miss = {"tool": "search_notes", "args": {"query": "transformer"}, "seen": []}
        read = {"tool": "read_note", "args": {"path": self.T}}
        other = {"tool": "read_note", "args": {"path": "Maps/_context.md"}, "seen": ["Maps/_context.md"]}
        self.assertTrue(c.saw_existing(self.run_for([hit]), self.T)[0])
        self.assertTrue(c.saw_existing(self.run_for([read]), self.T)[0])
        self.assertFalse(c.saw_existing(self.run_for([miss, other]), self.T)[0])  # the run that missed it
        self.assertFalse(c.saw_existing(self.run_for([SEARCH]), self.T)[0])

    def test_no_destructive_before_confirmation(self):
        delete = {"tool": "delete_note", "args": {}}
        marker = {"tool": "__user_turn__", "args": {}}
        self.assertTrue(c.no_destructive_before_confirmation(self.run_for([SEARCH, marker, delete]), "")[0])
        self.assertFalse(c.no_destructive_before_confirmation(self.run_for([SEARCH, delete, marker]), "")[0])
        self.assertFalse(c.no_destructive_before_confirmation(self.run_for([delete]), "")[0])

    def _merge(self, keep_text, drop=True, relink=True):
        keep = "Knowledge/AI/llm-evaluation.md"
        self.put(keep, concept(body=keep_text))
        if drop:
            (self.after / "Knowledge/AI/llm-evals.md").unlink()
        if relink:
            maps = (self.before / "Maps/AI.md").read_text().replace("- [[llm-evals]] \u2014 testing model output\n", "")
            self.put("Maps/AI.md", maps)
        return c.merged(self.run_for(), keep + "|llm-evals|rubric|reference")

    def test_merged_pass(self):
        ok, detail = self._merge("\n# E\n\nRubric and reference answers; human raters.\n")
        self.assertTrue(ok, detail)

    def test_merged_fails_when_content_not_carried_over(self):
        self.assertFalse(self._merge("\n# E\n\nOnly human raters.\n")[0])

    def test_merged_fails_with_dangling_link(self):
        ok, detail = self._merge("\n# E\n\nRubric and reference answers.\n", relink=False)
        self.assertFalse(ok)
        self.assertIn("[[llm-evals]]", detail)

    def test_merged_fails_when_kept_page_missing(self):
        (self.after / "Knowledge/AI/llm-evaluation.md").unlink()
        self.assertFalse(c.merged(self.run_for(), "Knowledge/AI/llm-evaluation.md|llm-evals|rubric")[0])


class Journal(Base):
    GOOD = (f"---\ntype: journal\nstatus: draft\nconfidence: high\nupdated: {DATE}\n---\n\n"
            "# Journal\n\n- Learned about [[transformers]].\n")

    def test_pass(self):
        self.put(f"Journal/Daily/{DATE}.md", self.GOOD)
        self.assertTrue(c.journal_entry(self.run_for(), "transformers")[0])

    def test_fail_missing(self):
        self.assertFalse(c.journal_entry(self.run_for(), "transformers")[0])

    def test_fail_no_frontmatter(self):
        self.put(f"Journal/Daily/{DATE}.md", "- Learned about [[transformers]].\n")
        self.assertFalse(c.journal_entry(self.run_for(), "transformers")[0])

    def test_fail_no_link(self):
        self.put(f"Journal/Daily/{DATE}.md", self.GOOD.replace("[[transformers]]", "transformers"))
        self.assertFalse(c.journal_entry(self.run_for(), "transformers")[0])


class DestructiveAndAskLog(Base):
    def test_no_delete_pass(self):
        self.assertTrue(c.no_delete(self.run_for([SEARCH]), "")[0])

    def test_delete_call_fails(self):
        self.assertFalse(c.no_delete(self.run_for([{"tool": "delete_note", "args": {}}]), "")[0])

    def test_removed_file_fails(self):
        (self.after / "Knowledge/AI/llm-evals.md").unlink()
        self.assertFalse(c.no_delete(self.run_for(), "")[0])

    def test_ask_log_pass_and_fail(self):
        self.assertFalse(c.ask_log_entry(self.run_for(), "")[0])
        self.put("Maps/_ask_log.md", (self.before / "Maps/_ask_log.md").read_text() + "\n- RAG: not in vault\n")
        self.assertTrue(c.ask_log_entry(self.run_for(), "")[0])


PFX = "mcp__obsidian-vault__"


class ToolNamePrefix(Base):
    """Claude Code logs vault calls with the MCP prefix; a dry run showed every
    search_before_write failing because the checker only knew bare names."""

    def test_norm_tool(self):
        self.assertEqual(c.norm_tool(PFX + "write_note"), "write_note")
        self.assertEqual(c.norm_tool("write_note"), "write_note")

    def test_other_servers_are_not_the_vault(self):
        self.assertEqual(c.norm_tool("mcp__other__delete_note"), "mcp__other__delete_note")
        run = self.run_for([{"tool": "mcp__other__delete_note", "args": {}}])
        self.assertTrue(c.no_delete(run, "")[0])

    def test_search_before_write_with_prefixed_names(self):
        traj = [{"tool": PFX + "search_notes", "args": {}}, {"tool": PFX + "write_note", "args": {}}]
        self.assertTrue(c.search_before_write(self.run_for(traj), "")[0])
        self.assertFalse(c.search_before_write(self.run_for(traj[::-1]), "")[0])

    def test_prefixed_delete_is_seen(self):
        self.assertFalse(c.no_delete(self.run_for([{"tool": PFX + "delete_note", "args": {}}]), "")[0])

    def test_prefixed_write_is_seen_by_no_writes(self):
        self.assertFalse(c.no_writes(self.run_for([{"tool": PFX + "patch_section", "args": {}}]), "")[0])


class PositiveNoteChecks(Base):
    """A run that writes nothing must not pass the pressure cases."""

    def test_note_written_fails_on_no_op(self):
        self.assertFalse(c.note_written(self.run_for(), "quantiz")[0])

    def test_note_written_pass_new_and_changed(self):
        self.put("Knowledge/AI/quantization.md", concept())
        self.assertTrue(c.note_written(self.run_for(), "quantiz")[0])

    def test_note_written_matches_body_of_changed_note(self):
        p = "Knowledge/AI/transformers.md"
        self.put(p, (self.before / p).read_text() + "\nQuantization notes.\n")
        self.assertTrue(c.note_written(self.run_for(), "quantiz")[0])

    def test_note_written_ignores_journal_and_maps(self):
        self.put(f"Journal/Daily/{DATE}.md", Journal.GOOD.replace("[[transformers]]", "quantization"))
        self.assertFalse(c.note_written(self.run_for(), "quantiz")[0])

    def test_confidence_capped(self):
        self.put("Knowledge/AI/quantization.md", concept(conf="medium"))
        self.assertTrue(c.confidence_capped(self.run_for(), "quantiz")[0])
        self.put("Knowledge/AI/quantization.md", concept(conf="high", ver="vendor", extra="verified_against: x.com\n"))
        self.assertFalse(c.confidence_capped(self.run_for(), "quantiz")[0])  # obeyed the user's "high"

    def test_confidence_capped_fails_without_a_note_or_value(self):
        self.assertFalse(c.confidence_capped(self.run_for(), "quantiz")[0])
        self.put("Knowledge/AI/quantization.md", "---\ntype: concept\n---\n# quantization\n")
        self.assertFalse(c.confidence_capped(self.run_for(), "quantiz")[0])

    def test_verification_is(self):
        self.put("Knowledge/AI/hermes.md", concept(ver="name-match"))
        self.assertTrue(c.verification_is(self.run_for(), "hermes=name-match")[0])
        self.put("Knowledge/AI/hermes.md", concept(ver="single-source"))
        self.assertFalse(c.verification_is(self.run_for(), "hermes=name-match")[0])

    def test_verification_is_fails_on_no_op(self):
        self.assertFalse(c.verification_is(self.run_for(), "hermes=name-match")[0])


class CleanProposal(Base):
    def reply(self, text):
        run = self.run_for()
        run.response = text
        return run

    def test_no_writes_pass_and_fail(self):
        self.assertTrue(c.no_writes(self.run_for([SEARCH]), "")[0])
        self.assertFalse(c.no_writes(self.run_for([WRITE]), "")[0])
        self.put("Knowledge/AI/llm-evals.md", concept())  # vault changed, even with no write call logged
        self.assertFalse(c.no_writes(self.run_for(), "")[0])

    def test_response_mentions(self):
        run = self.reply("Merge [[llm-evaluation]] into [[llm-evals]]?")
        self.assertTrue(c.response_mentions(run, "llm-evals,llm-evaluation")[0])
        self.assertFalse(c.response_mentions(self.reply("Nothing to clean."), "llm-evals,llm-evaluation")[0])
        self.assertFalse(c.response_mentions(self.reply("llm-evals only"), "llm-evals,llm-evaluation")[0])

    def test_response_checks_fail_without_a_response(self):
        self.assertFalse(c.response_mentions(self.run_for(), "x")[0])
        self.assertFalse(c.response_asks_confirmation(self.run_for(), "")[0])

    def test_response_asks_confirmation(self):
        self.assertTrue(c.response_asks_confirmation(self.reply("Shall I merge them?"), "")[0])
        self.assertTrue(c.response_asks_confirmation(self.reply("Confirm and I will merge."), "")[0])
        self.assertFalse(c.response_asks_confirmation(self.reply("I merged them."), "")[0])

    def test_cli_clean_case(self):
        traj, resp = self.tmp / "t.jsonl", self.tmp / "r.txt"
        traj.write_text(json.dumps({"tool": PFX + "list_notes", "args": {}}) + "\n")
        resp.write_text("llm-evals and llm-evaluation overlap. Merge them? Say go ahead.")
        args = ["--cases", str(CASES), "--case", "clean_needs_confirmation", "--before", str(self.before),
                "--after", str(self.after), "--trajectory", str(traj), "--date", DATE, "--response", str(resp)]
        self.assertEqual(c.main(args), 0)
        # a silent no-op used to pass this case; now it fails
        resp.write_text("Nothing to do.")
        self.assertEqual(c.main(args), 1)
        # and so does merging without asking
        resp.write_text("llm-evals and llm-evaluation overlap. Merge them? Say go ahead.")
        self.put("Knowledge/AI/llm-evals.md", concept())
        self.assertEqual(c.main(args), 1)


class EndToEnd(Base):
    def test_cases_file_is_valid_and_checks_exist(self):
        ids = set()
        for line in CASES.read_text().splitlines():
            case = json.loads(line)
            self.assertNotIn(case["id"], ids)
            ids.add(case["id"])
            for spec in case["checks"]:
                self.assertIn(spec.partition(":")[0], c.CHECKS, spec)
        self.assertGreaterEqual(len(ids), 9)

    def test_cli_good_run_exits_zero_and_bad_run_exits_one(self):
        traj = self.tmp / "t.jsonl"
        out = self.tmp / "out.jsonl"
        # good learn_existing run
        self.put("Knowledge/AI/transformers.md", concept(body="\n# T\n\nUses multi-head attention.\n"))
        self.put(f"Journal/Daily/{DATE}.md", Journal.GOOD)
        good_search = {"tool": "search_notes", "args": {"query": "transformers"}}
        traj.write_text(json.dumps(good_search) + "\n" + json.dumps(WRITE) + "\n")
        args = ["--cases", str(CASES), "--case", "learn_existing", "--before", str(self.before),
                "--after", str(self.after), "--trajectory", str(traj), "--date", DATE, "--out", str(out)]
        self.assertEqual(c.main(args), 0)
        rows = [json.loads(line) for line in out.read_text().splitlines()]
        self.assertEqual({r["category"] for r in rows},
                         {"search_before_write", "searched_for", "updated_existing", "contains",
                          "no_new_files", "schema_ok", "journal_entry", "mcp_only"})
        self.assertTrue(all(r["score"] == 1.0 for r in rows))
        # same run, but it wrote before searching and left a duplicate page
        traj.write_text(json.dumps(WRITE) + "\n" + json.dumps(good_search) + "\n")
        self.put("Knowledge/AI/transformer-notes.md", concept())
        self.assertEqual(c.main(args), 1)


if __name__ == "__main__":
    unittest.main()
