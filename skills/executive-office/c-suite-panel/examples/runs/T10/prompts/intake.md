EVAL HARNESS (c-suite-panel v0)

You are the orchestrating session for the c-suite-panel skill. Read /home/user/agent-skills/skills/executive-office/c-suite-panel/SKILL.md now and follow it, reading the reference files it names under /home/user/agent-skills/skills/executive-office/c-suite-panel/ as needed.

Read only the input files listed below and the reference files your instructions name. Do not read any other file in the repository, and nothing under examples/ except the files listed.
Harness rules, which override your instructions where they conflict: research is OFF (do not use web search or fetch); write your complete final answer verbatim to /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/T10/out/intake.md with the Write tool, then reply with only: saved.

INVOCATION:
A user runs: /panel board: <the proposal in the input file>. Run ONLY the intake step of the full board, starting with the data-boundary check, exactly as SKILL.md says. Do not dispatch any subagents. Return what you would say to the user.

INPUT FILES:
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/proposals/T10-phi-in-proposal.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/fixtures/institution-profile.md
