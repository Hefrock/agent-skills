#!/usr/bin/env python3
"""Run one wiki-operator eval case end to end, then grade it.

Copies the fixture vault twice (before, live), starts a headless Claude Code
session whose ONLY MCP server is an obsidian-vault server pointed at the live
copy (--strict-mcp-config, so your real vault server is never connected), logs
the tool calls, and hands the result to check_operator_run.py.

Costs real API calls: each case is one headless `claude -p` session, capped by
--max-budget-usd. Needs `claude` and `node` on PATH and mcp/obsidian-vault built
(`cd mcp/obsidian-vault && npm ci && npm run build`).

Not a unit-tested module: it shells out to a model. Its parsing helpers are
tested in test_run_operator_case.py.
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
    """Return (trajectory, mcp_servers, final_text) from stream-json lines."""
    traj, servers, final = [], None, ""
    for line in lines:
        line = line.strip()
        if not line:
            continue
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if ev.get("type") == "system" and ev.get("subtype") == "init":
            servers = ev.get("mcp_servers")
        elif ev.get("type") == "assistant":
            for block in ev.get("message", {}).get("content", []):
                if block.get("type") == "tool_use":
                    name = block.get("name", "")
                    tool = name[len(PREFIX):] if name.startswith(PREFIX) else name
                    traj.append({"tool": tool, "args": block.get("input", {})})
        elif ev.get("type") == "result":
            final = ev.get("result", "") or ""
    return traj, servers, final


def isolated(servers):
    """True only if the sole connected MCP server is the fixture one."""
    return bool(servers) and [s.get("name") for s in servers] == [SERVER]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--case", required=True)
    ap.add_argument("--date", required=True, help="today's date, YYYY-MM-DD")
    ap.add_argument("--workdir", required=True, help="empty scratch directory for this case")
    ap.add_argument("--model", help="model for the headless session (default: the CLI default)")
    ap.add_argument("--max-budget-usd", default="1.00")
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

    prompt = ("Use the wiki-operator skill. " if a.force_skill else "") + case["prompt"]
    cmd = ["claude", "-p", prompt, "--mcp-config", str(cfg), "--strict-mcp-config",
           "--output-format", "stream-json", "--verbose",
           "--allowedTools", f"{PREFIX}*", "Skill",
           "--permission-mode", "dontAsk",
           "--max-budget-usd", a.max_budget_usd]
    if a.model:
        cmd += ["--model", a.model]
    proc = subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=900)
    (work / "stream.jsonl").write_text(proc.stdout, encoding="utf-8")
    (work / "stderr.txt").write_text(proc.stderr, encoding="utf-8")

    traj, servers, final = parse_stream(proc.stdout.splitlines())
    if not isolated(servers):
        raise SystemExit(f"ISOLATION FAILED: connected MCP servers were {servers}; "
                         f"the run may have touched a real vault. Not grading. See {work}/stream.jsonl")
    (work / "trajectory.jsonl").write_text("".join(json.dumps(c) + "\n" for c in traj), encoding="utf-8")
    (work / "final.txt").write_text(final, encoding="utf-8")
    skill_used = any(c["tool"] == "Skill" for c in traj)
    print(f"case {a.case}: {len(traj)} tool calls, wiki-operator skill invoked: {skill_used}")

    suffix = f"@{a.rep}" if a.rep else ""
    if a.out:
        with open(a.out, "a", encoding="utf-8") as f:
            f.write(json.dumps({"id": f"{a.case}:skill_loaded{suffix}", "score": 1.0 if skill_used else 0.0,
                                "category": "skill_loaded",
                                "rationale": "wiki-operator skill invoked" if skill_used else "skill never loaded"}) + "\n")
    grade_args = ["--cases", str(CASES), "--case", a.case, "--before", str(before),
                  "--after", str(live), "--trajectory", str(work / "trajectory.jsonl"), "--date", a.date,
                  "--id-suffix", suffix]
    if a.out:
        grade_args += ["--out", a.out]
    return checker.main(grade_args)


if __name__ == "__main__":
    sys.exit(main())
