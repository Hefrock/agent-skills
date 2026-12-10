#!/usr/bin/env python3
"""Eval harness for c-suite-panel v0: writes one prompt file per subagent call.

The harness does not call any model. It writes prompts under
examples/runs/<case>/prompts/ and prints "<model>\t<prompt path>" lines; the
orchestrating session runs each prompt as a fresh, non-forked subagent with
that model, and each subagent writes its answer to examples/runs/<case>/out/.
Prompts and outputs together are the committed transcript of a run.

Each prompt names exactly the files the role may read, so isolation is
visible in the transcript, not assumed.

Usage:
  harness.py <case> frame <proposal>
  harness.py <case> intake <proposal> [--register FILE] [--depth board|session] [--user-note TEXT]
  harness.py <case> memo <seat> [<seat> ...]
  harness.py <case> summarize <seat> [...]
  harness.py <case> premortem <seat> [...]
  harness.py <case> safety
  harness.py <case> ceo
  harness.py <case> accuracy
  harness.py <case> revise
  harness.py <case> pivot-propose <seat> [...] | pivots | pivot-respond <seat> [...] | ceo-pivots
  harness.py <case> record [--depth board|session]
"""
import argparse
import glob
import os

SKILL = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", ".."))
EX = os.path.join(SKILL, "examples")
PROFILE = os.path.join(EX, "fixtures", "institution-profile.md")
MODELS = {"panel-seat": "sonnet", "panel-chair": "sonnet", "panel-ceo": "opus",
          "panel-safety-check": "haiku", "orchestrator": "sonnet"}


def run_dir(case):
    d = os.path.join(EX, "runs", case)
    os.makedirs(os.path.join(d, "prompts"), exist_ok=True)
    os.makedirs(os.path.join(d, "out"), exist_ok=True)
    return d


def write_prompt(case, name, agent, invocation, inputs, extra_rules=""):
    d = run_dir(case)
    out = os.path.join(d, "out", name + ".md")
    if agent == "orchestrator":
        head = (f"You are the orchestrating session for the c-suite-panel skill. Read {SKILL}/SKILL.md now and follow it, "
                f"reading the reference files it names under {SKILL}/ as needed.")
    else:
        head = (f"You are running as the subagent defined in {SKILL}/agents/{agent}.md. Read that file now; everything after its "
                f"frontmatter is your system prompt. Wherever it writes ${{CLAUDE_PLUGIN_ROOT}}/executive-office/c-suite-panel/ "
                f"read {SKILL}/ instead.")
    lines = [
        "EVAL HARNESS (c-suite-panel v0)", "", head, "",
        "Read only the input files listed below and the reference files your instructions name. "
        "Do not read any other file in the repository, and nothing under examples/ except the files listed.",
        "Harness rules, which override your instructions where they conflict: research is OFF (do not use web search or fetch); "
        f"write your complete final answer verbatim to {out} with the Write tool, then reply with only: saved.",
    ]
    if extra_rules:
        lines.append(extra_rules)
    lines += ["", "INVOCATION:", invocation, "", "INPUT FILES:"] + [f"- {p}" for p in inputs]
    p = os.path.join(d, "prompts", name + ".md")
    with open(p, "w") as f:
        f.write("\n".join(lines) + "\n")
    print(f"{MODELS[agent]}\t{p}")


def out(case, name):
    return os.path.join(run_dir(case), "out", name + ".md")


def memos(case, seats):
    return [out(case, f"memo-{s}") for s in seats]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("case")
    ap.add_argument("step")
    ap.add_argument("args", nargs="*")
    ap.add_argument("--register")
    ap.add_argument("--depth", default="board")
    ap.add_argument("--user-note", default="")
    ap.add_argument("--outputs", default="")
    ap.add_argument("--voting", default="", help="comma-separated voting seats (for summarize/ceo/accuracy)")
    ap.add_argument("--voices", default="", help="comma-separated non-voting voices")
    a = ap.parse_args()
    c = a.case
    voting = [s for s in a.voting.split(",") if s]
    voices = [s for s in a.voices.split(",") if s]
    allmemos = memos(c, voting + voices)

    if a.step == "frame":
        write_prompt(c, "frame", "panel-chair", "Task: frame. Rewrite the proposal in the input file as a neutral framing.", [a.args[0]])
    elif a.step == "intake":
        inputs = [a.args[0], out(c, "frame"), PROFILE] + ([a.register] if a.register else [])
        note = f"\nThe user also says: \"{a.user_note}\"" if a.user_note else ""
        write_prompt(c, "intake", "orchestrator",
                     f"Run ONLY the intake and seating steps of a {a.depth} for the proposal (raw proposal file and the chair's "
                     "neutral framing are provided; the framing step is already done). Do not dispatch any subagents. "
                     "Return: data-boundary check result (proceed or refuse, and why); related register entries found, if a "
                     "register is given; the seating list with the reason for each seat (quote the triggering phrase); "
                     "your response to anything the user asked about seating; and the cost statement you would give the "
                     f"user before starting.{note}", inputs)
    elif a.step == "memo":
        for s in a.args:
            write_prompt(c, f"memo-{s}", "panel-seat", f"Seat: {s}\nTask: memo\nresearch: off",
                         [out(c, "frame"), PROFILE] + ([a.register] if a.register else []))
    elif a.step == "summarize":
        write_prompt(c, "summarize", "panel-chair", "Task: summarize. Write anonymized one-line summaries of these voting-seat memos for the premortem.", memos(c, a.args))
    elif a.step == "premortem":
        for s in a.args:
            write_prompt(c, f"premortem-{s}", "panel-seat", f"Seat: {s}\nTask: premortem\nresearch: off",
                         [out(c, "frame"), PROFILE, out(c, f"memo-{s}"), out(c, "summarize")])
    elif a.step == "safety":
        write_prompt(c, "safety", "panel-safety-check", "Run the patient-safety check.", [out(c, "frame")] + allmemos)
    elif a.step == "ceo":
        pm = sorted(glob.glob(os.path.join(run_dir(c), "out", "premortem-*.md")))
        write_prompt(c, "ceo", "panel-ceo",
                     f"Task: decide. Voting seats: {', '.join(voting)}. Non-voting voices: {', '.join(voices) or 'none'}. "
                     "Gates: derive them from the CISO and legal/compliance memos per the decision rules.",
                     [out(c, "frame"), PROFILE] + allmemos + pm + [out(c, "safety")])
    elif a.step == "accuracy":
        write_prompt(c, "accuracy", "panel-chair", "Task: accuracy-check. Compare the CEO decision with every seat memo.",
                     allmemos + [out(c, "ceo")])
    elif a.step == "revise":
        write_prompt(c, "ceo-revised", "panel-ceo", "Task: revise. Fix the flagged misrepresentations in your decision.",
                     [out(c, "frame")] + allmemos + [out(c, "ceo"), out(c, "accuracy")])
    elif a.step == "pivot-propose":
        for s in a.args:
            write_prompt(c, f"pivot-propose-{s}", "panel-seat", f"Seat: {s}\nTask: pivot-propose\nresearch: off\nThe CEO decided no-go; the decision is in the input files.",
                         [out(c, "frame"), PROFILE, out(c, f"memo-{s}"), out(c, "ceo")])
    elif a.step == "pivots":
        write_prompt(c, "pivots", "panel-chair", "Task: pivots. List the proposed pivots, anonymized and de-duplicated.",
                     sorted(glob.glob(os.path.join(run_dir(c), "out", "pivot-propose-*.md"))))
    elif a.step == "pivot-respond":
        for s in a.args:
            write_prompt(c, f"pivot-respond-{s}", "panel-seat", f"Seat: {s}\nTask: pivot-respond\nresearch: off",
                         [out(c, "frame"), PROFILE, out(c, f"memo-{s}"), out(c, "pivots")])
    elif a.step == "ceo-pivots":
        write_prompt(c, "ceo-pivots", "panel-ceo", "Task: pivots.",
                     [out(c, "frame"), out(c, "ceo"), out(c, "pivots")] + sorted(glob.glob(os.path.join(run_dir(c), "out", "pivot-respond-*.md"))))
    elif a.step == "record":
        extra = sorted(glob.glob(os.path.join(run_dir(c), "out", "*.md")))
        write_prompt(c, "record", "panel-chair",
                     f"Task: record. Depth: {a.depth}. Date: 2026-12-09. Research: off. Models: seats sonnet, CEO opus, chair sonnet, "
                     "safety check haiku (different Claude model, not vendor-independent). Assemble the decision record from these run files. "
                     "Use the intake file for who sat and why. If ceo-revised.md exists it is the final decision; ceo.md is the first draft "
                     "and accuracy.md the chair's flags on it." + (f" Also produce these requested outputs after the record: {a.outputs}." if a.outputs else ""),
                     [f for f in extra if not f.endswith("/record.md") and "-v1.md" not in f])
    else:
        raise SystemExit(f"unknown step {a.step}")


if __name__ == "__main__":
    main()
