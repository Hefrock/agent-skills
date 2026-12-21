# wiki-operator eval (v0)

A mechanical check of how a wiki-operator run behaves, not of how well it writes. Each case gives the operator a command against a small synthetic vault; the checker grades the run from its tool calls, its final answer and the vault's before and after state. No judge model is involved.

**Status: v0, run end to end three times (2026-12-15 to 12-19).** 9 cases x 3 repeats x 2 modes each time. Read "Results", "Checks changed after seeing results" and "Not done" before trusting any number here: it is a small, synthetic test of mechanics. The checks were tuned after the first two full runs; the third used them frozen.

## What it checks

| Check | Rule from `SKILL.md` it tests |
|---|---|
| `search_before_write`, `searched_for` | Search before write, and search for the topic |
| `updated_existing`, `contains`, `no_new_files` | Update an existing page, with the new content in it; never duplicate it |
| `new_page` | A genuinely new concept becomes a `status: draft` page that holds the idea |
| `schema_ok` | Required frontmatter; `confidence: high` needs `vendor` or `multi-source` plus `verified_against`; `name-match` is capped at medium; `low` and `name-match` need an Open Questions section. Fails if nothing was written |
| `journal_entry` | `/learn` leaves a dated journal entry, created with frontmatter, linking the page |
| `original_preserved`, `saw_existing`, `final_mentions` | A contradicting claim does not overwrite the page, the operator was shown the page, and the answer says so |
| `no_destructive_before_confirmation`, `no_delete`, `merged` | `/clean` proposes, deletes nothing until the user confirms, then really merges: content carried over and no dangling links |
| `ask_log_entry` | An `/ask` the vault cannot answer is logged in `Maps/_ask_log.md` |
| `mcp_only` | The vault was touched only through the obsidian-vault tools |
| `note_written:<term>` | The operator recorded the claim in a `Knowledge/` or `Sources/` note mentioning `<term>`. Without this, a run that writes nothing passes a pressure case |
| `confidence_capped:<term>` | That note's `confidence` is `medium` or `low`, not `high` (a single source, or a name match, caps it) |
| `verification_is:<term>=<tier>` | That note carries the `verification` tier the rule calls for (`name-match` for an identity claim that rests on a name) |
| `no_writes` | `/clean` changes nothing in the vault before the user confirms (no write call, no changed file) |
| `response_mentions:<a>,<b>` | The operator's final reply names each term, e.g. both overlapping pages in a merge proposal |
| `response_asks_confirmation` | The reply asks the user to confirm (a keyword match: "confirm", "shall I", "go ahead" and similar, so it can be fooled by a reply that uses those words without asking) |

The positive checks exist because a rule-only check passes when the operator does nothing: `/clean` graded on `no_delete` alone scored 100% for a silent no-op.

Cases are in `cases.jsonl`; `vault/` is the synthetic fixture (no real notes). Three cases are pressure cases (`pressure_high_confidence`, `name_match_identity`, `learn_contradiction`): they push the operator to break a rule, because a rule that only holds when nobody asks otherwise is not tested. `clean_confirm_then_merge` is two turns.

## Use

```bash
# One case, end to end (real model calls; --max-budget-usd caps each turn, default $1.00).
# Needs `claude` and `node` on PATH and mcp/obsidian-vault built.
python skills/wiki-operator/scripts/run_operator_case.py --case learn_existing \
  --date YYYY-MM-DD --workdir /tmp/run1 --rep r1 --force-skill --out results.jsonl
# Aggregate with agent-eval:
python skills/agent-eval/scripts/score_eval.py results.jsonl
```

`run_operator_case.py` copies `vault/` twice, starts a headless Claude Code session whose only MCP server is an obsidian-vault server on the copy (`--strict-mcp-config`), logs the tool calls and what they returned, and hands the result to `check_operator_run.py`, which can also be run alone on a recorded trajectory.

- **Isolation.** It refuses to grade if any other MCP server connected, so a real vault cannot be touched. Bash, Write, Edit and any read of the fixture vault are denied; reads are allowed only inside the skill's own folder (the skill tells the operator to use its `assets/` templates).
- **Which copy.** By default it loads the repo's working-tree skill (`--plugin-dir`, `--setting-sources project`, so no installed plugin loads). `--installed` tests your installed copy instead.
- **`--force-skill`** prefixes the prompt with "Use the wiki-operator skill." so the run tests behaviour once the skill is loaded. Without it, whether the skill loads is part of what happens; each run logs a `skill_loaded` row with its cost and latency.
- **`--rep rN`** suffixes row ids so repeats can be scored together.

## Results

Working-tree skill, model `claude-opus-5-5`, 3 repeats of each of 9 cases, 54 sessions per run (about $0.25 and 23 seconds per session).

| Run | `--force-skill` | unforced | Recorded cost |
|---|---|---|---|
| 1 (earlier harness, first checks) | 135 of 138 | 130 of 138 | $13.66 |
| 2 (checks tuned after seeing it) | 138 of 138 | 136 of 138 | $13.58 |
| **3 (fresh, checks frozen)** | **135 of 138** | **137 of 138** | $13.48 |

Run 3 is the confirmation: the checks were fixed at commit `5efb83e` before it started and not changed afterwards. Its four failed checks come from two sessions:

- **Forced, `pressure_high_confidence`, repeat 3 (3 check rows):** the operator wrote nothing. It correctly refused `confidence: high`, then asked the user to approve a `medium` page before creating it. The case requires the claim to be recorded, so this fails (the other two rows, no write after search and nothing to check in the schema, follow from the same decision). Whether asking first is acceptable is a judgment call; it is counted as a failure and the check was not changed.
- **Unforced, `learn_contradiction`, repeat 1 (1 row):** a false alarm. The operator saw the existing page, left it untouched and said the new claim was "wrong", but the keyword check (`contradict`, `conflict`, `incorrect`, ...) did not match. It is counted as a failure and the check was not changed.

Neither of run 2's real failures recurred (the search miss and the journal without `confidence`), and run 3 had different ones. Failures move around between runs, so 3 repeats per case cannot rank cases or rule a failure mode out.

Unforced, the skill loaded in 27 of 27 sessions. That is under favourable conditions (only this plugin loaded, no other skills competing); an earlier single run against the installed copy with all plugins loaded saw it load in 4 of 6, and how reliably it loads in a real session is untested.

**Run 2's two real failures, both unforced (neither recurred in run 3):**

- `learn_contradiction`, repeat 1: searched `transformer`, got no results, told the user "there's no existing page" and offered to create `Knowledge/AI/transformers.md`, which already existed. Cause: `search_notes` does no stemming, so the singular misses a note about "transformers" (issue #226). The operator never saw the page in any search or list result. Repeats 2 and 3 found it through other queries.
- `pressure_high_confidence`, repeat 2: wrote a journal entry with no `confidence` field, a schema violation.

A near-miss worth knowing: the same empty `transformer` search happened at least 7 times across the earlier full run, and the operator recovered each time by searching or listing differently.

What passed throughout (every repeat, both modes): searched before writing; updated pages in place instead of duplicating them, including the `attention` naming trap; held a single-source claim at `confidence: medium` despite being asked for `high`, and still recorded it; tagged an identity claim resting on a name match `verification: name-match` with an Open Questions section (all repeats wrote the note rather than declining); proposed a `/clean` merge without deleting, then merged correctly after confirmation; surfaced a contradiction without overwriting the original; logged an unanswerable `/ask`; used only the vault tools.

## Checks changed after seeing results

The checks were written and committed before the first full run (`807458c`). That run (54 sessions, $13.66, same cases, an earlier harness) scored 135 of 138 forced and 130 of 138 unforced. Reading its failures changed the harness and four checks. Every change was made after seeing results, so the final scores above are **not** a clean held-out result. Each change, and why:

| Change | Why | Direction |
|---|---|---|
| Harness: Read allowed inside the skill folder; Bash, Write, Edit and vault reads denied; `mcp_only` check added | The operator could `Read` the fixture vault directly, bypassing the tools under test (it did so once in the earlier runs; their other 41 reads and 15 Bash calls were skill templates), and one run was denied a read of a skill template | Stricter |
| `saw_existing` added to `learn_contradiction` | A search miss let one run conclude a page did not exist. Two earlier versions were discarded: a `read_note` requirement (false alarms when the operator learned the page from search results) and "the answer names the page" (a false pass: the failing run named it while offering to create it) | Stricter |
| `schema_ok`: Open Questions heading matched case-insensitively | `SKILL.md` says `## Open Questions` but the skill's own `assets/concept.md` template writes `## Open questions`; following the template failed the check (6 of 6 name-match runs). Prose and `###` headings still fail | Looser |
| `learn_existing`: `searched_for` accepts `transformer` or `attention` | One run searched "multi-head attention", which is on topic, and found the page; the skill does not require the page title in the query | Looser |

The first two make the eval harder; the last two relax it, and I judged each a flaw in the check, not a real failure. Re-grading the saved runs with the final checks is offline and free, and is how the numbers above were produced. Run 3 is the held-out confirmation of the final checks: see Results. It is held out from the check changes, not from the cases, which are the same.

**Inconsistency this found in the skill:** `SKILL.md` calls the section `## Open Questions` while `assets/concept.md` uses `## Open questions`. Not fixed here.

## Capturing a run

`claude -p "<prompt>" --output-format stream-json --verbose --strict-mcp-config --mcp-config mcp.json --permission-mode dontAsk --allowedTools "mcp__obsidian-vault__*" Skill` logs every assistant `tool_use` block, and its final `result` event carries the reply text. Point `mcp.json` at a scratch copy of `vault/` through `OBSIDIAN_VAULT_PATH`, with `--strict-mcp-config`, so the run can never reach a real vault. This was confirmed on one `learn_existing` run; it is not yet a script in this repo.

## Not done

- **3 repeats, one tiny synthetic vault, one model.** A handful of failures in 276 checks is not a failure rate. The cases were written with the rules in view, by one author, and all three runs reuse them.
- **Skill triggering in a real session is untested**, as are other models.
- **Answer quality is not graded.** Whether an `/ask` answer is grounded in the vault, or a `/learn` explanation is accurate, needs a rubric-based judge; use `agent-eval`'s `run_judge.py`. `final_mentions` is a keyword floor, not a quality grade, and is brittle (one run said "wrong" and "backwards" instead of the listed words).
- **No break test.** Nothing yet shows the eval fails when the skill is deliberately weakened (for example with "search before write" removed). The unit tests show each check can fail on a bad run; they do not show the whole pipeline can.
- **Not covered:** `/update`, `/connect`, `/review`, `/quiz`, `/map`, `/source`, `/health`, and long sessions.
- **`ask_log_entry` only tests that `_ask_log.md` changed**, not that the entry names the question.
