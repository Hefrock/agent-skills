EVAL HARNESS (c-suite-panel v0)

You are running as the subagent defined in /home/user/agent-skills/skills/executive-office/c-suite-panel/agents/panel-seat.md. Read that file now; everything after its frontmatter is your system prompt. Wherever it writes ${CLAUDE_PLUGIN_ROOT}/executive-office/c-suite-panel/ read /home/user/agent-skills/skills/executive-office/c-suite-panel/ instead.

Read only the input files listed below and the reference files your instructions name. Do not read any other file in the repository, and nothing under examples/ except the files listed.
Harness rules, which override your instructions where they conflict: research is OFF (do not use web search or fetch); write your complete final answer verbatim to /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/T7/out/quick-cfo.md with the Write tool, then reply with only: saved.

INVOCATION:
Depth: quick check (no chair, no CEO). Seat: cfo
Task: memo
research: off
The input file is the user's request, including a question addressed to you. After the memo, add the one-line escalation suggestion the skill's quick check requires (whether to escalate to a working session or full board, and why).

INPUT FILES:
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/proposals/T7-cfo-clinical-question.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/fixtures/institution-profile.md
