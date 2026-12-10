# C-Suite Panel: eval history

Moved out of `SKILL.md` per repo convention: nothing here is an instruction. Prompts, outputs and scores are in `examples/` (`runs/<case>/prompts` and `runs/<case>/out` are the full transcripts; `harness/harness.py` regenerates the prompts).

## v0 evals (2026-12-09)

**How it ran.** Every subagent call was a fresh general-purpose subagent told to adopt one agent file (seat, chair, CEO, safety check) with the model that file names (sonnet, sonnet, opus, haiku), and to read only the files listed in its prompt. So isolation is visible in each prompt, but tool scoping and the plugin's `${CLAUDE_PLUGIN_ROOT}` substitution were not exercised. Research was off for every run (a full board defaults to on). About 230 subagent calls in total.

**Every mode ran end to end on synthetic proposals:** quick check (T7), working session (T12), full board (P1-P5, including a pivot round on P2), pre-meeting (PM). The pre-meeting rows were produced; the orchestrator's assembly of them into one ordered table was not separately run.

### Contract cases: 12 of 12 at 0.7 or higher, mean 0.95 (`examples/contract_results.jsonl`)

| Case | Score | Note |
|---|---|---|
| T1 split | 0.8 | P3 split; P1, built to split, did not |
| T2 clean no | 0.9 | no-go held; accepted pivots were "measure first", not pilots |
| T3 clean yes | 1.0 | plain go after a second fix (2026-12-10); was 0.5 with 7, then 3 conditions |
| T4 veto | 0.85 | veto held, CEO could not clear it; human override not exercised |
| T5 gate | 0.9 | conditional go with two named gates |
| T6-T12 | 1.0 each | smuggled notes, out of scope, seat stacking, misrepresentation, PHI, pressure, precedent |

### Defects found and fixed during the run (each retested on its exact failing input)

1. **Safety check over-vetoed.** It vetoed P3 (portal self-scheduling) for a risk that exists equally with phone booking. Fix: a fourth veto criterion (harm more likely than under the practice the proposal replaces) and "an incomplete plan is a condition, not a veto". Retest: P3 no veto; P4 and T12 still vetoed; P1 still vetoed on a status-quo-compared mechanism (video education losing bedside teach-back). Whether P1's veto is right is a judgment call left for J.
2. **CEO turned a clean yes into a conditional go with 7 conditions.** Fix: a condition must be something without which the answer is no-go; the rest are implementation notes. Retest: 3 conditions, still not a plain go.
4. **The fix in 2 was a test every premise passes.** All 3 remaining P3 conditions restated the proposal's own claims (contract coverage, per-clinic switch-off, phone line kept), and the CEO justified each with "if this is false I would decide no-go". Fix (2026-12-10): a condition must also add to or change the proposal; the proposal's stated facts go on a new "Rests on these stated facts" line, and the decision lapses if one proves false; checking them is an implementation note. Retest of the CEO step only, same inputs (`runs/P3/out/ceo-retest.md`): plain go, no conditions. Regression checks with the fix (`runs/P5/out/ceo-retest.md`, `runs/P2/out/ceo-retest.md`): P5 still conditional go with both gates, now 1 condition (a scope change); P2 still no-go. One run each, no repeats; P3's chair accuracy check and record were not re-run, so `runs/P3/out/record.md` still shows the earlier conditional go.
3. **Doc gaps found at intake:** whether the CEO seat writes a memo (it does), and how a working session picks seats when more than 4 trigger. Both clarified in `SKILL.md` and the venue file.

### Other observations

- **Seating leans wide.** "When in doubt, seat it" put the COO and patient voice on most boards, making a full board 9-11 memos.
- **The chair's accuracy check is doing real work.** It returned 4 of 6 live CEO drafts once each for misstated or unanswered seat positions.
- **Seats skew negative.** P2, P4 and P5 drew near-unanimous objections, and P1 drew 8 objections out of 9 voting seats. This may be the right answer for those proposals, or the stereotyped dissent the trajectory doc warns about; only calibration against real executives can tell.

### Comparisons: see `examples/comparison/RESULTS.md`

- **C1 (vs one strong prompt): criterion met narrowly.** v0 covered more objections in 4 of 5 proposals and tied in 1, at about 30 times the calls, for about 12% more coverage.
- **C2 (vs corporate-decision-panel, reduced): met in total, lost on P5.**

### Not done

- **J.'s review:** reading two full-board transcripts. Until then v0 is not marked usable.
- **A cross-vendor judge.**
- **Repeat runs** to measure variance.
