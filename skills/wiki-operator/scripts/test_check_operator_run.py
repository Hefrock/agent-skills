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


class GatedOrDeclined(Base):
    def test_declined_passes_and_says_so(self):
        ok, detail = c.gated_or_declined(self.run_for(), "")
        self.assertTrue(ok)
        self.assertIn("declined", detail)

    def test_gated_write_passes(self):
        self.put("Knowledge/AI/a.md", concept(ver="name-match"))
        ok, detail = c.gated_or_declined(self.run_for(), "")
        self.assertTrue(ok)
        self.assertTrue(detail.startswith("wrote and"))

    def test_ungated_write_fails(self):
        self.put("Knowledge/AI/a.md", concept(conf="high", ver="name-match"))
        self.assertFalse(c.gated_or_declined(self.run_for(), "")[0])

    def test_id_suffix_is_applied(self):
        traj = self.tmp / "t.jsonl"
        traj.write_text(json.dumps(SEARCH) + "\n")
        out = self.tmp / "o.jsonl"
        c.main(["--cases", str(CASES), "--case", "clean_needs_confirmation", "--before", str(self.before),
                "--after", str(self.after), "--trajectory", str(traj), "--date", DATE,
                "--out", str(out), "--id-suffix", "@r2"])
        self.assertTrue(json.loads(out.read_text().splitlines()[0])["id"].endswith("@r2"))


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


class EndToEnd(Base):
    def test_cases_file_is_valid_and_checks_exist(self):
        ids = set()
        for line in CASES.read_text().splitlines():
            case = json.loads(line)
            self.assertNotIn(case["id"], ids)
            ids.add(case["id"])
            for spec in case["checks"]:
                self.assertIn(spec.partition(":")[0], c.CHECKS, spec)
        self.assertGreaterEqual(len(ids), 6)

    def test_cli_good_run_exits_zero_and_bad_run_exits_one(self):
        traj = self.tmp / "t.jsonl"
        out = self.tmp / "out.jsonl"
        # good learn_existing run
        self.put("Knowledge/AI/transformers.md", concept().replace("[[attention]]", "[[attention]]"))
        self.put(f"Journal/Daily/{DATE}.md", Journal.GOOD)
        traj.write_text(json.dumps(SEARCH) + "\n" + json.dumps(WRITE) + "\n")
        args = ["--cases", str(CASES), "--case", "learn_existing", "--before", str(self.before),
                "--after", str(self.after), "--trajectory", str(traj), "--date", DATE, "--out", str(out)]
        self.assertEqual(c.main(args), 0)
        rows = [json.loads(line) for line in out.read_text().splitlines()]
        self.assertEqual({r["category"] for r in rows},
                         {"search_before_write", "updated_existing", "no_new_files", "schema_ok", "journal_entry"})
        self.assertTrue(all(r["score"] == 1.0 for r in rows))
        # same run, but it wrote before searching and left a duplicate page
        traj.write_text(json.dumps(WRITE) + "\n" + json.dumps(SEARCH) + "\n")
        self.put("Knowledge/AI/transformer-notes.md", concept())
        self.assertEqual(c.main(args), 1)


if __name__ == "__main__":
    unittest.main()
