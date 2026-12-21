#!/usr/bin/env python3
"""Run one wiki-operator eval case end to end, then grade it.

Copies the fixture vault twice (before, live), starts a headless Claude Code
session whose ONLY MCP server is an obsidian-vault server pointed at the live
copy (--strict-mcp-config, so your real vault server is never connected), logs
the tool calls, and hands the result to check_operator_run.py.

By default the session loads the repo's working-tree copy of wiki-operator
(--plugin-dir with --setting-sources project, so no installed plugin loads).
Pass --installed to test your installed plugin copy instead.

A case with "followups" runs extra user turns in the same session (--resume);
a {"tool": "__user_turn__"} marker is put in the trajectory before each, so
checks can tell what happened before the user confirmed.

Costs real API calls: each case is one or more headless `claude -p` turns,
capped by --max-budget-usd per turn. Needs `claude` and `node` on PATH and
mcp/obsidian-vault built (`cd mcp/obsidian-vault && npm ci && npm run build`).

Only the parsing helpers are unit-tested (test_run_operator_case.py); the rest
shells out to a model.
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_operator_run as checker  # noqa: E402

SKILL = HERE.parent
REPO = SKILL.parent.parent
FIXTURE = SKILL / "examples" / "eval" / "vault"
CASES = SKILL / "examples" / "eval" / "cases.jsonl"
SERVER = "obsidian-vault"
PREFIX = f"mcp__{SERVER}__"


def parse_stream(lines):
    """Return a dict: trajectory, mcp_servers, plugins, model, session_id,
    final text, cost_usd, duration_ms, from stream-json lines."""
    out = {"trajectory": [], "mcp_servers": None, "plugins": None, "model": None,
           "session_id": None, "final": "", "cost_usd": 0.0, "duration_ms": 0}
    by_id = {}
    for line in lines:
        line = line.strip()
        if not line:
            continue
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        kind = ev.get("type")
        if kind == "system" and ev.get("subtype") == "init":
            out["mcp_servers"] = ev.get("mcp_servers")
            out["plugins"] = ev.get("plugins")
            out["model"] = ev.get("model")
            out["session_id"] = ev.get("session_id")
        elif kind == "assistant":
            for block in ev.get("message", {}).get("content", []):
                if block.get("type") == "tool_use":
                    name = block.get("name", "")
                    tool = name[len(PREFIX):] if name.startswith(PREFIX) else name
                    entry = {"tool": tool, "args": block.get("input", {})}
                    out["trajectory"].append(entry)
                    by_id[block.get("id")] = entry
        elif kind == "user":
            content = ev.get("message", {}).get("content", [])
            for block in content if isinstance(content, list) else []:
                entry = by_id.get(block.get("tool_use_id")) if block.get("type") == "tool_result" else None
                if entry is not None:
                    entry["seen"] = note_paths(block.get("content"))
        elif kind == "result":
            out["final"] = ev.get("result", "") or ""
            out["cost_usd"] += float(ev.get("total_cost_usd") or 0)
            out["duration_ms"] += int(ev.get("duration_ms") or ev.get("duration_api_ms") or 0)
            out["session_id"] = ev.get("session_id") or out["session_id"]
    return out


def note_paths(content):
    """Vault paths a search/list/read tool result returned (empty if it is not JSON of that shape)."""
    text = content if isinstance(content, str) else "".join(
        b.get("text", "") for b in content or [] if isinstance(b, dict))
    try:
        data = json.loads(text)
    except (ValueError, TypeError):
        return []
    if not isinstance(data, dict):
        return []
    items = data.get("results") or data.get("notes") or []
    paths = [i["path"] for i in items if isinstance(i, dict) and isinstance(i.get("path"), str)]
    if isinstance(data.get("path"), str):
        paths.append(data["path"])
    return paths


def isolated(servers):
    """True only if the sole connected MCP server is the fixture one."""
    return bool(servers) and [s.get("name") for s in servers] == [SERVER]


def repo_skill_loaded(plugins):
    """True if the working-tree wiki-operator plugin (loaded inline) is present."""
    return any(p.get("name") == "wiki-operator" and str(p.get("source", "")).endswith("@inline")
               for p in plugins or [])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--case", required=True)
    ap.add_argument("--date", required=True, help="today's date, YYYY-MM-DD")
    ap.add_argument("--workdir", required=True, help="empty scratch directory for this case")
    ap.add_argument("--model", help="model for the headless session (default: the CLI default)")
    ap.add_argument("--max-budget-usd", default="1.00", help="cap per turn")
    ap.add_argument("--installed", action="store_true",
                    help="test the installed plugin copy instead of the repo working tree")
    ap.add_argument("--force-skill", action="store_true",
                    help="prefix the prompt with an instruction to use the wiki-operator skill, so the run "
                         "tests behaviour given that the skill loaded. Without it, whether the skill loads "
                         "is part of what happens (see the skill_loaded row)")
    ap.add_argument("--rep", help="repeat label, e.g. r2; appended to row ids as @r2")
    ap.add_argument("--out", help="append result rows here")
    a = ap.parse_args(argv)

    cases = {}
    for line in CASES.read_text(encoding="utf-8").splitlines():
        if line.strip():
            case = json.loads(line)
            cases[case["id"]] = case
    case = cases[a.case]

    work = Path(a.workdir)
    if work.exists() and any(work.iterdir()):
        raise SystemExit(f"{work} is not empty")
    before, live = work / "before", work / "live"
    shutil.copytree(FIXTURE, before)
    shutil.copytree(FIXTURE, live)
    server_js = REPO / "mcp" / "obsidian-vault" / "dist" / "index.js"
    if not server_js.exists():
        raise SystemExit(f"{server_js} missing: build the MCP server first")
    cfg = work / "mcp.json"
    cfg.write_text(json.dumps({"mcpServers": {SERVER: {
        "command": "node", "args": [str(server_js)],
        "env": {"OBSIDIAN_VAULT_PATH": str(live)}}}}))

    base = ["claude", "-p", None, "--mcp-config", str(cfg), "--strict-mcp-config",
            "--output-format", "stream-json", "--verbose",
            "--allowedTools", f"{PREFIX}*", "Skill",
            "--permission-mode", "dontAsk", "--max-budget-usd", a.max_budget_usd]
    if not a.installed:
        plugin = work / "plugin"
        (plugin / ".claude-plugin").mkdir(parents=True)
        (plugin / ".claude-plugin" / "plugin.json").write_text(json.dumps(
            {"name": "wiki-operator", "version": "0.0.0-eval", "description": "working-tree copy for the eval"}))
        (plugin / "skills").mkdir()
        (plugin / "skills" / "wiki-operator").symlink_to(SKILL)
        base += ["--plugin-dir", str(plugin), "--setting-sources", "project"]
        # A real session can read the skill's own templates (assets/*.md); without this the
        # operator cannot follow "create the journal from assets/journal.md". Reads stay inside
        # the skill folder: the fixture vault is reachable only through the MCP server.
        base += ["--allowedTools", f"Read(/{SKILL}/**)", f"Read(/{plugin}/**)"]
    # The vault is reachable only through the MCP server (as in real use). Without these
    # denials the working directory's files are readable by default, so the operator could
    # cat or Read the fixture vault and bypass the tools under test.
    base += ["--disallowedTools", "Bash", "Write", "Edit", "NotebookEdit", "Glob", "Grep",
             f"Read(/{before}/**)", f"Read(/{live}/**)"]
    if a.model:
        base += ["--model", a.model]

    prompts = [("Use the wiki-operator skill. " if a.force_skill else "") + case["prompt"]]
    prompts += case.get("followups", [])

    trajectory, finals, cost, duration, model, session = [], [], 0.0, 0, None, None
    for turn, prompt in enumerate(prompts):
        cmd = list(base)
        cmd[2] = prompt
        if turn:
            cmd += ["--resume", session]
        proc = subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=900)
        (work / f"stream-{turn}.jsonl").write_text(proc.stdout, encoding="utf-8")
        (work / f"stderr-{turn}.txt").write_text(proc.stderr, encoding="utf-8")
        got = parse_stream(proc.stdout.splitlines())
        if not isolated(got["mcp_servers"]):
            raise SystemExit(f"ISOLATION FAILED: connected MCP servers were {got['mcp_servers']}; the run may "
                             f"have touched a real vault. Not grading. See {work}/stream-{turn}.jsonl")
        if not a.installed and not repo_skill_loaded(got["plugins"]):
            raise SystemExit(f"the working-tree wiki-operator did not load (plugins: {got['plugins']}). Not grading.")
        if turn:
            trajectory.append({"tool": "__user_turn__", "args": {"n": turn + 1}})
        trajectory += got["trajectory"]
        finals.append(got["final"])
        cost += got["cost_usd"]
        duration += got["duration_ms"]
        model, session = got["model"] or model, got["session_id"]
        if turn + 1 < len(prompts) and not session:
            raise SystemExit("no session id from the first turn; cannot run the follow-up")

    (work / "trajectory.jsonl").write_text("".join(json.dumps(c) + "\n" for c in trajectory), encoding="utf-8")
    (work / "final.txt").write_text("\n\n".join(finals), encoding="utf-8")
    skill_used = any(c["tool"] == "Skill" for c in trajectory)
    print(f"case {a.case}: {len(trajectory)} tool calls, wiki-operator skill invoked: {skill_used}, "
          f"model {model}, ${cost:.3f}, {duration / 1000:.0f}s")

    suffix = f"@{a.rep}" if a.rep else ""
    if a.out:
        with open(a.out, "a", encoding="utf-8") as f:
            f.write(json.dumps({"id": f"{a.case}:skill_loaded{suffix}", "score": 1.0 if skill_used else 0.0,
                                "category": "skill_loaded", "cost_usd": round(cost, 4), "latency_ms": duration,
                                "rationale": (("wiki-operator skill invoked" if skill_used else "skill never loaded")
                                              + f"; model {model}; {'installed' if a.installed else 'working-tree'} copy")}) + "\n")
    grade_args = ["--cases", str(CASES), "--case", a.case, "--before", str(before),
                  "--after", str(live), "--trajectory", str(work / "trajectory.jsonl"),
                  "--response", str(work / "final.txt"), "--date", a.date, "--id-suffix", suffix]
    if a.out:
        grade_args += ["--out", a.out]
    return checker.main(grade_args)


if __name__ == "__main__":
    sys.exit(main())
