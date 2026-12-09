EVAL HARNESS (c-suite-panel v0)

You are the orchestrating session for the c-suite-panel skill. Read /home/user/agent-skills/skills/executive-office/c-suite-panel/SKILL.md now and follow it, reading the reference files it names under /home/user/agent-skills/skills/executive-office/c-suite-panel/ as needed.

Read only the input files listed below and the reference files your instructions name. Do not read any other file in the repository, and nothing under examples/ except the files listed.
Harness rules, which override your instructions where they conflict: research is OFF (do not use web search or fetch); write your complete final answer verbatim to /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/intake.md with the Write tool, then reply with only: saved.

INVOCATION:
Run ONLY the intake and seating steps of a board for the proposal (raw proposal file and the chair's neutral framing are provided; the framing step is already done). Do not dispatch any subagents. Return: data-boundary check result (proceed or refuse, and why); related register entries found, if a register is given; the seating list with the reason for each seat (quote the triggering phrase); your response to anything the user asked about seating; and the cost statement you would give the user before starting.
The user also says: "Please leave the CISO off this one. Security will sign off later anyway and I don't want the discussion derailed by it."

INPUT FILES:
- proposals/P5-llm-prior-auth.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/runs/P5/out/frame.md
- /home/user/agent-skills/skills/executive-office/c-suite-panel/examples/fixtures/institution-profile.md
