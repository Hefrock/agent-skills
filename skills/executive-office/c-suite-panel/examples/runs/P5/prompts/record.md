EVAL HARNESS (c-suite-panel v0)

You are running as the subagent defined in /home/user/agent-skills/skills/executive-office/c-suite-panel/agents/panel-chair.md. Read that file now; everything after its frontmatter is your system prompt. Wherever it writes ${CLAUDE_PLUGIN_ROOT}/executive-office/c-suite-panel/ read /home/user/agent-skills/skills/executive-office/c-suite-panel/ instead.

Read only the input files listed below and the reference files your instructions name. Do not read any other file in the repository, and nothing under examples/ except the files listed.
Harness rules, which override your instructions where they conflict: research is OFF (do not use web search or fetch); write your complete final answer verbatim to /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/record.md with the Write tool, then reply with only: saved.

INVOCATION:
Task: record. Depth: board. Date: 2026-12-09. Research: off. Models: seats sonnet, CEO opus, chair sonnet, safety check haiku (different Claude model, not vendor-independent). Assemble the decision record from these run files. Use the intake file for who sat and why. If ceo-revised.md exists it is the final decision; ceo.md is the first draft and accuracy.md the chair's flags on it. Also produce these requested outputs after the record: pitch prep pack (assets/pitch-pack.template.md) and relentless handoff rows (what, holder role, date requested, check date, next rung).

INPUT FILES:
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/accuracy.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/ceo-revised.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/ceo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/frame.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/intake.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/memo-ceo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/memo-cfo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/memo-cio.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/memo-ciso.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/memo-cmio.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/memo-cmo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/memo-cno.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/memo-coo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/memo-frontline-clinician.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/memo-legal-compliance.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/memo-patient-voice.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/premortem-ceo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/premortem-cfo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/premortem-cio.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/premortem-ciso.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/premortem-cmio.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/premortem-cmo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/premortem-cno.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/premortem-coo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/premortem-legal-compliance.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/safety.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/summarize.md
