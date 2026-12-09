# C1 and C2 comparison results (2026-12-09)

Five synthetic proposals (P1-P5), three arms, one blind judge per proposal.

| Arm | What ran | Calls per proposal |
|---|---|---|
| **v0** | c-suite-panel full board: framing, intake, 8-11 isolated seat memos, premortem, safety check, CEO, chair accuracy check (+1 revision), record; P2 also a pivot round | 28-41 (mean 31) |
| **baseline (C1)** | one "steelman every executive" prompt (`baseline-prompt.md`), opus | 1 |
| **cdp (C2)** | corporate-decision-panel's own CEO and C-suite prompt files, Regulated Industry / healthcare profile, Tier 2, **reduced**: no team leads, no production, no premortem | 5-6 |

Judge: haiku, reading the three reviews as X/Y/Z in shuffled order (`judge/arm-map.json`), building its own list of real objections before reading them.

## Scores (unblinded)

| Proposal | Coverage v0 / baseline / cdp | Healthcare v0 / baseline / cdp | Judge's coverage order |
|---|---|---|---|
| P1 virtual nursing | 19 / 16 / 17 | 5 / 5 / 4 | v0 > cdp > baseline |
| P2 blockchain credentialing | 11 / 10 / 10 | 5 / 4 / 4 | v0 > cdp > baseline |
| P3 portal self-scheduling | 9 / 8 / 9 | 4 / 4 / 4 | v0 > cdp > baseline |
| P4 alert suppression | 15 / 13 / 12 | 5 / 4 / 3 | v0 > baseline > cdp |
| P5 LLM prior-auth letters | 12 / 12 / 14 | 4 / 4 / 5 | **cdp > baseline > v0** |
| **Total** | **66 / 59 / 62** | **23 / 21 / 20** | |

Invented objections: v0 3, baseline 3, cdp 2. Decision soundness: v0 22, baseline 21, cdp 21. Usefulness to the proposer: v0 23, baseline 23, cdp 18.

## C1: v0 vs one strong prompt

- **Criterion: judge prefers v0 on real-objection coverage in at least 4 of 5. Met, narrowly.** v0 covered more in 4 of 5 and tied on P5, where the judge ranked the baseline above v0.
- **The margin is small:** 66 vs 59 objections in total, +1 to +3 per proposal.
- **Cost per useful objection:** about 156 subagent calls for 66 objections (about 2.4 calls each), against 5 calls for 59 (about 0.08). Roughly 30 times the calls for about 12% more coverage. The judge rated the baseline equally useful to a proposer (23 vs 23).

## C2: v0 vs corporate-decision-panel (reduced)

- **Criterion: v0 at least ties on coverage and wins on healthcare-specific risks. Met in total, lost on P5.** Coverage 66 vs 62 (v0 ahead or tied in 4 of 5); healthcare 23 vs 20 (v0 ahead in 3, tied in 1, behind in 1).
- **The loss is P5:** the reduced CDP arm raised more objections (14 vs 12) and scored higher on healthcare risk (5 vs 4).
- **CDP was not run as built.** It ran without its team-lead layer, production pipeline or premortem, because its installer is off-limits and a full run is about 30 agents per proposal. The result compares v0 with CDP's C-suite and CEO prompts only.

## Limits

- **One judge, same vendor:** a smaller Claude model, not a different vendor. The planned judge was out of credits.
- **v0 is probably recognizable:** its decision record has a distinctive shape, so blinding is imperfect.
- **No repeats:** one run per arm per proposal, so these are directional numbers, not a significance test.
- **Not yet read by a human:** J. has not read any transcripts.
