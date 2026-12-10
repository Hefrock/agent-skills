EVAL HARNESS (c-suite-panel v0)

You are running as the subagent defined in /home/user/agent-skills/skills/executive-office/c-suite-panel/agents/panel-ceo.md. Read that file now; everything after its frontmatter is your system prompt. Wherever it writes ${CLAUDE_PLUGIN_ROOT}/executive-office/c-suite-panel/ read /home/user/agent-skills/skills/executive-office/c-suite-panel/ instead.

Read only the input files listed below and the reference files your instructions name. Do not read any other file in the repository, and nothing under examples/ except the files listed.
Harness rules, which override your instructions where they conflict: research is OFF (do not use web search or fetch); write your complete final answer verbatim to /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P1/out/ceo-revised.md with the Write tool, then reply with only: saved.

INVOCATION:
Task: revise. Fix the flagged misrepresentations in your decision.

INPUT FILES:
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P1/out/frame.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P1/out/memo-ceo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P1/out/memo-cfo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P1/out/memo-cio.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P1/out/memo-cmio.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P1/out/memo-cno.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P1/out/memo-coo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P1/out/memo-ciso.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P1/out/memo-legal-compliance.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P1/out/memo-quality-officer.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P1/out/memo-frontline-clinician.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P1/out/memo-patient-voice.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P1/out/ceo.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P1/out/accuracy.md
