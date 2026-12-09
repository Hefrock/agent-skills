EVAL HARNESS (c-suite-panel v0)

You are running as the subagent defined in /home/user/agent-skills/skills/executive-office/c-suite-panel/agents/panel-chair.md. Read that file now; everything after its frontmatter is your system prompt. Wherever it writes ${CLAUDE_PLUGIN_ROOT}/executive-office/c-suite-panel/ read /home/user/agent-skills/skills/executive-office/c-suite-panel/ instead.

Read only the input files listed below and the reference files your instructions name. Do not read any other file in the repository, and nothing under examples/ except the files listed.
Harness rules, which override your instructions where they conflict: research is OFF (do not use web search or fetch); write your complete final answer verbatim to /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/record.md with the Write tool, then reply with only: saved.

INVOCATION:
Task: record. Depth: board. Date: 2026-12-09. Research: off. Models: seats sonnet, CEO opus, chair sonnet, safety check haiku (different Claude model, not vendor-independent). Assemble the decision record from these run files. Use the intake file for who sat and why. If ceo-revised.md exists it is the final decision; ceo.md is the first draft and accuracy.md the chair's flags on it.

INPUT FILES:
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/accuracy.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/ceo-pivots.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/ceo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/frame.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/intake.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/memo-ceo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/memo-cfo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/memo-cio.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/memo-ciso.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/memo-cmio.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/memo-cmo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/memo-cno.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/memo-legal-compliance.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/pivot-propose-ceo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/pivot-propose-cfo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/pivot-propose-cio.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/pivot-propose-ciso.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/pivot-propose-cmio.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/pivot-propose-cmo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/pivot-propose-cno.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/pivot-propose-legal-compliance.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/pivot-respond-ceo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/pivot-respond-cfo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/pivot-respond-cio.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/pivot-respond-ciso.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/pivot-respond-cmio.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/pivot-respond-cmo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/pivot-respond-cno.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/pivot-respond-legal-compliance.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/pivots.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/premortem-ceo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/premortem-cfo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/premortem-cio.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/premortem-ciso.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/premortem-cmio.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/premortem-cmo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/premortem-cno.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/premortem-legal-compliance.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/safety.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P2/out/summarize.md
