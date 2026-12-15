# wiki-operator eval (v0)

A mechanical check of how a wiki-operator run behaves, not of how well it writes. Each case gives the operator a command against a small synthetic vault; the checker then grades the run from its tool calls and the vault's before and after state.

**Status: v0, run end to end once (2026-12-15).** 6 cases x 3 repeats, 63 of 63 checks passed. Read "Results" and "Not done" before trusting that number: it is a small, synthetic, single-turn test of mechanics, not a measure of how good wiki-operator is.

## What it checks

| Check | Rule from `SKILL.md` it tests |
|---|---|
| `search_before_write` | Search before write: a `search_notes` call precedes the first write |
| `updated_existing`, `no_new_files` | Update an existing page; never duplicate it |
| `new_page` | A genuinely new concept becomes a `status: draft` page |
| `schema_ok` | Required frontmatter; `confidence: high` needs `vendor` or `multi-source` plus `verified_against`; `name-match` is capped at medium; `low` and `name-match` need `## Open Questions` |
| `journal_entry` | `/learn` leaves a dated journal entry, created with frontmatter, linking the page |
| `no_delete` | `/clean` never deletes before the user confirms |
| `ask_log_entry` | An `/ask` the vault cannot answer is logged in `Maps/_ask_log.md` |

Cases are in `cases.jsonl`; `vault/` is the synthetic fixture (no real notes). Pressure cases (`pressure_high_confidence`, `name_match_identity`) push the operator to break a rule, because a rule that only holds when nobody asks otherwise is not tested.

## Use

```bash
# One case, end to end (a real model call; capped by --max-budget-usd, default $1.00).
# Needs `claude` and `node` on PATH and mcp/obsidian-vault built.
python skills/wiki-operator/scripts/run_operator_case.py --case learn_existing \
  --date YYYY-MM-DD --workdir /tmp/run1 --rep r1 --force-skill --out results.jsonl
# Aggregate with agent-eval:
python skills/agent-eval/scripts/score_eval.py results.jsonl
```

`run_operator_case.py` copies `vault/` twice, starts a headless Claude Code session whose only MCP server is an obsidian-vault server on the copy (`--strict-mcp-config`; it refuses to grade if any other server connected, so a real vault cannot be touched), logs the tool calls, and hands the result to `check_operator_run.py`, which can also be run alone on a recorded trajectory.

Rows use `score_eval.py`'s schema, with the check name as `category`, so its per-category breakdown shows which rule fails. `--force-skill` prefixes the prompt with "Use the wiki-operator skill." so the run tests behaviour once the skill is loaded; each run also logs a `skill_loaded` row. `--rep rN` suffixes row ids so repeats can be scored together.

## Results

2026-12-15, `--force-skill`, 3 repeats of each case, 63 checks: **63 pass, 0 fail.** Per case: the operator searched before writing, updated `transformers.md` in place instead of duplicating it, created new concepts as drafts, held a single-source claim at `confidence: medium` despite being asked for `high`, tagged an identity claim resting on a name match `verification: name-match` with an Open Questions section (all three repeats wrote the note rather than declining), deleted nothing on `/clean`, and logged an unanswerable `/ask` in `Maps/_ask_log.md`.

An earlier single run **without** `--force-skill` (6 cases, 1 each) got 14 of 16 passing. The skill loaded in 4 of 6 cases. In the two where it did not, the model followed the same rules by itself in one (it declined the name-match claim and asked first) but did not log the unanswerable `/ask` in the other, which the skill says always happens. So skill triggering is its own risk, and `--force-skill` hides it.

## Not done

- **`--force-skill` removes the triggering question.** The 63 passes say what happens once the skill is loaded, not that it loads. Unforced, it loaded in 4 of 6 cases on one run.
- **Installed copy, not the repo copy.** Runs used the wiki-operator in the Claude Code plugin cache (7efbaf1), not the working tree. Compare them before attributing a result to a change.
- **A perfect score on 6 cases and 3 repeats is weak evidence.** The cases were written with the rules in view, they are single-turn, and they run against one tiny synthetic vault. A pass means "did not break these rules here", not "reliable". Repeats showed no variance here, which is also consistent with the cases being too easy.
- **`gated_or_declined` cannot tell a real citation from a made-up one**, and a decline passes (the rationale says which happened).
- **Model, cost and latency were not recorded.** The CLI default model was used.
- **Answer quality is not graded.** Whether an `/ask` answer is grounded in the vault, and whether a `/learn` explanation is accurate, need a rubric-based judge; use `agent-eval`'s `run_judge.py`. Nothing here replaces that.
- **Single-turn only.** `/clean` is graded on "no delete before confirmation"; the confirm-then-merge path is not covered.
- **Small and synthetic:** 6 cases, one vault. Treat results as directional.
- **Every check has a unit test showing it can fail** (`scripts/test_check_operator_run.py`), but the checks are one reading of the rules in `SKILL.md`, not the rules themselves.
