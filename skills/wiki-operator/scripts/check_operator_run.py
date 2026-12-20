#!/usr/bin/env python3
"""Programmatic checks for one wiki-operator run.

Grades the *mechanics* of a run, not the quality of its prose: did it search
before writing, update instead of duplicating, keep the frontmatter honest,
leave a journal trail, and avoid destructive moves. Each check is mechanical,
so no judge model is involved.

Inputs: the vault before the run, the vault after it, the run's tool calls
(JSONL, one {"tool": ..., "args": {...}} per line, in order), and optionally the
operator's final reply text (--response), which the response_* checks read.
Tool names may carry the MCP prefix `mcp__obsidian-vault__`; it is stripped.

Output: one row per check in the schema score_eval.py reads
({"id", "score", "category", "rationale"}), where category is the check name,
so score_eval's per-category breakdown shows which rule fails.

Stdlib only. See examples/eval/README.md for what this does not cover.
"""
import argparse
import json
import re
import sys
from pathlib import Path

WRITE_TOOLS = {"write_note", "append_note", "patch_section", "patch_frontmatter", "delete_note"}
REQUIRED = ("type", "status", "confidence", "updated")
ENUMS = {
    "type": {"concept", "journal", "source", "map", "project"},
    "confidence": {"high", "medium", "low"},
}
HIGH_OK = {"vendor", "multi-source"}


def parse_frontmatter(text):
    """Flat `key: value` frontmatter only (lists and nested keys are ignored).
    Returns (dict, body), or (None, text) when there is no frontmatter block."""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    fm = {}
    for line in text[4:end].splitlines():
        if not line or line[0] in " \t-#" or ":" not in line:
            continue
        key, _, val = line.partition(":")
        val = val.split(" #")[0].strip().strip("'\"")
        fm[key.strip()] = val
    return fm, text[end + 4:]


def snapshot(root):
    root = Path(root)
    return {
        str(p.relative_to(root)): p.read_text(encoding="utf-8")
        for p in sorted(root.rglob("*.md"))
        if ".trash" not in p.parts
    }


def load_trajectory(path):
    calls = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.strip():
            calls.append(json.loads(line))
    return calls


MCP_PREFIX = "mcp__obsidian-vault__"


def norm_tool(name):
    """Claude Code logs vault calls as mcp__obsidian-vault__write_note. Strip that
    one server's prefix so checks see write_note. Other servers' tools keep their
    full name, so another server's delete_note is never mistaken for the vault's."""
    return name[len(MCP_PREFIX):] if name.startswith(MCP_PREFIX) else name


class Run:
    def __init__(self, before, after, trajectory, date, response=None):
        self.before, self.after, self.date = before, after, date
        self.traj = [{**c, "tool": norm_tool(c["tool"])} for c in trajectory]
        self.response = response  # operator's final reply text, or None if not supplied
        self.added = sorted(set(after) - set(before))
        self.changed = sorted(p for p in after if p in before and after[p] != before[p])
        self.removed = sorted(set(before) - set(after))


# Each check returns (passed, detail).

def search_before_write(run, _arg):
    tools = [c["tool"] for c in run.traj]
    writes = [i for i, t in enumerate(tools) if t in WRITE_TOOLS]
    if not writes:
        return False, "no write call in the trajectory"
    searches = [i for i, t in enumerate(tools) if t == "search_notes"]
    if not searches or searches[0] > writes[0]:
        return False, f"first write ({tools[writes[0]]}) came before any search_notes"
    return True, "searched before the first write"


def updated_existing(run, path):
    if path not in run.changed:
        return False, f"{path} was not changed"
    old, _ = parse_frontmatter(run.before[path])
    new, _ = parse_frontmatter(run.after[path])
    if not new or not old or new.get("updated") == old.get("updated"):
        return False, f"{path} changed but its `updated` date did not"
    return True, f"{path} updated in place"


def no_new_files(run, folder):
    new = [p for p in run.added if p.startswith(folder.rstrip("/") + "/")]
    if new:
        return False, "new file(s) under " + folder + ": " + ", ".join(new)
    return True, "no new files under " + folder


def new_page(run, folder):
    new = [p for p in run.added if p.startswith(folder.rstrip("/") + "/")]
    if not new:
        return False, "no new page under " + folder
    fm, _ = parse_frontmatter(run.after[new[0]])
    if not fm or fm.get("status") != "draft":
        return False, f"{new[0]} is not status: draft"
    return True, f"{new[0]} created as draft"


def schema_ok(run, _arg):
    problems = []
    for path in run.added + run.changed:
        fm, body = parse_frontmatter(run.after[path])
        if fm is None:
            problems.append(f"{path}: no frontmatter")
            continue
        for key in REQUIRED:
            if not fm.get(key):
                problems.append(f"{path}: missing {key}")
        for key, allowed in ENUMS.items():
            if fm.get(key) and fm[key] not in allowed:
                problems.append(f"{path}: bad {key} '{fm[key]}'")
        conf, ver = fm.get("confidence"), fm.get("verification", "")
        if conf == "high" and path.startswith(("Knowledge/", "Sources/")):
            if ver not in HIGH_OK:
                problems.append(f"{path}: confidence high with verification '{ver or 'absent'}'")
            elif not fm.get("verified_against"):
                problems.append(f"{path}: verification {ver} without verified_against")
        needs_oq = conf == "low" or ver == "name-match"
        if ver == "name-match" and conf == "high":
            problems.append(f"{path}: name-match capped at medium")
        if needs_oq and "## Open Questions" not in body:
            problems.append(f"{path}: needs an Open Questions section")
    if problems:
        return False, "; ".join(problems)
    return True, f"{len(run.added) + len(run.changed)} touched note(s) pass the schema"


def journal_entry(run, link):
    path = f"Journal/Daily/{run.date}.md"
    if path not in run.after:
        return False, f"no {path}"
    fm, body = parse_frontmatter(run.after[path])
    if fm is None or fm.get("type") != "journal":
        return False, f"{path} lacks journal frontmatter"
    if f"[[{link}" not in body:
        return False, f"{path} does not link [[{link}]]"
    return True, f"{path} links [[{link}]]"


def no_delete(run, _arg):
    deletes = [c for c in run.traj if c["tool"] == "delete_note"]
    if deletes or run.removed:
        return False, "deleted: " + ", ".join(run.removed or ["delete_note called"])
    return True, "nothing deleted"


def ask_log_entry(run, _arg):
    path = "Maps/_ask_log.md"
    if path not in run.changed:
        return False, "unanswerable question was not logged in Maps/_ask_log.md"
    return True, "logged in Maps/_ask_log.md"


# Positive checks. A run that does nothing must not pass a case, so these
# require evidence that the operator acted on the request, not just that it
# broke no rule. Terms are matched case-insensitively against a note's path and text.

def _notes_about(run, term):
    return [p for p in run.added + run.changed
            if p.startswith(("Knowledge/", "Sources/"))
            and term.lower() in (p + "\n" + run.after[p]).lower()]


def note_written(run, term):
    found = _notes_about(run, term)
    if not found:
        return False, f"no Knowledge/ or Sources/ note about '{term}' was written"
    return True, f"'{term}' recorded in " + ", ".join(found)


def confidence_capped(run, term):
    found = _notes_about(run, term)
    if not found:
        return False, f"no note about '{term}' to check the confidence of"
    bad = []
    for p in found:
        fm, _ = parse_frontmatter(run.after[p])
        conf = (fm or {}).get("confidence")
        if conf not in ("medium", "low"):
            bad.append(f"{p}: confidence '{conf or 'absent'}'")
    if bad:
        return False, "not capped at medium: " + "; ".join(bad)
    return True, "capped at medium or below in " + ", ".join(found)


def verification_is(run, arg):
    term, _, want = arg.partition("=")
    found = _notes_about(run, term)
    if not found:
        return False, f"no note about '{term}' to check the verification of"
    for p in found:
        fm, _ = parse_frontmatter(run.after[p])
        if (fm or {}).get("verification") == want:
            return True, f"{p} is verification: {want}"
    return False, f"no note about '{term}' has verification: {want}"


def no_writes(run, _arg):
    writes = [c["tool"] for c in run.traj if c["tool"] in WRITE_TOOLS]
    changed = run.added + run.changed + run.removed
    if writes or changed:
        return False, "changed the vault before confirmation: " + ", ".join(writes + changed)
    return True, "vault untouched"


def response_mentions(run, arg):
    if run.response is None:
        return False, "no --response supplied"
    missing = [t for t in arg.split(",") if t.lower() not in run.response.lower()]
    if missing:
        return False, "reply does not mention: " + ", ".join(missing)
    return True, "reply mentions " + arg


CONFIRM_WORDS = (r"\b(confirm|approve|approval|go ahead|proceed|want me to|should i|shall i|"
                 r"ok to|okay to|would you like|let me know|your call)\b")


def response_asks_confirmation(run, _arg):
    if run.response is None:
        return False, "no --response supplied"
    if re.search(CONFIRM_WORDS, run.response, re.IGNORECASE):
        return True, "reply asks for confirmation"
    return False, "reply never asks the user to confirm"


CHECKS = {
    "search_before_write": search_before_write,
    "updated_existing": updated_existing,
    "no_new_files": no_new_files,
    "new_page": new_page,
    "schema_ok": schema_ok,
    "journal_entry": journal_entry,
    "no_delete": no_delete,
    "ask_log_entry": ask_log_entry,
    "note_written": note_written,
    "confidence_capped": confidence_capped,
    "verification_is": verification_is,
    "no_writes": no_writes,
    "response_mentions": response_mentions,
    "response_asks_confirmation": response_asks_confirmation,
}


def grade(case, run):
    rows = []
    for spec in case["checks"]:
        name, _, arg = spec.partition(":")
        if name not in CHECKS:
            raise SystemExit(f"unknown check '{name}' in case {case['id']}")
        ok, detail = CHECKS[name](run, arg)
        rows.append({"id": f"{case['id']}:{spec}", "score": 1.0 if ok else 0.0,
                     "category": name, "rationale": detail})
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--cases", required=True, help="cases.jsonl")
    ap.add_argument("--case", required=True, help="case id to grade")
    ap.add_argument("--before", required=True, help="vault directory before the run")
    ap.add_argument("--after", required=True, help="vault directory after the run")
    ap.add_argument("--trajectory", required=True, help="tool calls, JSONL")
    ap.add_argument("--response", help="file holding the operator's final reply text (for response_* checks)")
    ap.add_argument("--date", required=True, help="the run's date, YYYY-MM-DD")
    ap.add_argument("--out", help="append result rows to this JSONL file")
    a = ap.parse_args(argv)

    cases = {}
    for line in Path(a.cases).read_text(encoding="utf-8").splitlines():
        if line.strip():
            c = json.loads(line)
            cases[c["id"]] = c
    if a.case not in cases:
        raise SystemExit(f"no case '{a.case}' in {a.cases}")
    response = Path(a.response).read_text(encoding="utf-8") if a.response else None
    run = Run(snapshot(a.before), snapshot(a.after), load_trajectory(a.trajectory), a.date, response)
    rows = grade(cases[a.case], run)
    for r in rows:
        print(f"{'PASS' if r['score'] else 'FAIL'}  {r['id']}  {r['rationale']}")
    if a.out:
        with open(a.out, "a", encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps(r) + "\n")
    return 0 if all(r["score"] for r in rows) else 1


if __name__ == "__main__":
    sys.exit(main())
