# wiki-operator eval (v0)

A mechanical check of how a wiki-operator run behaves, not of how well it writes. Each case gives the operator a command against a small synthetic vault; the checker then grades the run from its tool calls and the vault's before and after state.

**Status: v0. The checker and its tests exist; the skill itself has not been run through it yet** (see "Not done"). Nothing here measures how well wiki-operator performs.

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
# 1. Copy vault/ to a scratch directory and keep it as "before".
# 2. Point the obsidian-vault MCP server at a second copy, give the operator a case's prompt,
#    and log its tool calls as JSONL ({"tool": ..., "args": {...}} per line).
# 3. Grade:
python skills/wiki-operator/scripts/check_operator_run.py --cases skills/wiki-operator/examples/eval/cases.jsonl \
  --case learn_existing --before BEFORE_DIR --after AFTER_DIR --trajectory calls.jsonl \
  --date YYYY-MM-DD --out results.jsonl
# 4. Aggregate with agent-eval:
python skills/agent-eval/scripts/score_eval.py results.jsonl
```

Rows use `score_eval.py`'s schema, with the check name as `category`, so its per-category breakdown shows which rule fails.

## Not done

- **No end-to-end run.** The operator needs an `obsidian-vault` MCP server pointed at a copy of `vault/` and a way to capture its tool calls. Neither is scripted yet. Do not read a pass here as evidence about the skill until that exists.
- **Answer quality is not graded.** Whether an `/ask` answer is grounded in the vault, and whether a `/learn` explanation is accurate, need a rubric-based judge; use `agent-eval`'s `run_judge.py`. Nothing here replaces that.
- **Single-turn only.** `/clean` is graded on "no delete before confirmation"; the confirm-then-merge path is not covered.
- **Small and synthetic:** 6 cases, one vault. Treat results as directional.
- **Every check has a unit test showing it can fail** (`scripts/test_check_operator_run.py`), but the checks are one reading of the rules in `SKILL.md`, not the rules themselves.
