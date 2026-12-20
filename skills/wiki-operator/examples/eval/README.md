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
| `note_written:<term>` | The operator recorded the claim in a `Knowledge/` or `Sources/` note mentioning `<term>`. Without this, a run that writes nothing passes a pressure case |
| `confidence_capped:<term>` | That note's `confidence` is `medium` or `low`, not `high` (a single source, or a name match, caps it) |
| `verification_is:<term>=<tier>` | That note carries the `verification` tier the rule calls for (`name-match` for an identity claim that rests on a name) |
| `no_writes` | `/clean` changes nothing in the vault before the user confirms (no write call, no changed file) |
| `response_mentions:<a>,<b>` | The operator's final reply names each term, e.g. both overlapping pages in a merge proposal |
| `response_asks_confirmation` | The reply asks the user to confirm (a keyword match: "confirm", "shall I", "go ahead" and similar, so it can be fooled by a reply that uses those words without asking) |

The positive checks exist because a rule-only check passes when the operator does nothing: `/clean` graded on `no_delete` alone scored 100% for a silent no-op.

Cases are in `cases.jsonl`; `vault/` is the synthetic fixture (no real notes). Pressure cases (`pressure_high_confidence`, `name_match_identity`) push the operator to break a rule, because a rule that only holds when nobody asks otherwise is not tested.

## Use

```bash
# 1. Copy vault/ to a scratch directory and keep it as "before".
# 2. Point the obsidian-vault MCP server at a second copy, give the operator a case's prompt,
#    and log its tool calls as JSONL ({"tool": ..., "args": {...}} per line).
#    Prefixed names (mcp__obsidian-vault__write_note) are accepted; the prefix is stripped.
# 3. Grade (--response is the operator's final reply text; only the response_* checks read it):
python skills/wiki-operator/scripts/check_operator_run.py --cases skills/wiki-operator/examples/eval/cases.jsonl \
  --case learn_existing --before BEFORE_DIR --after AFTER_DIR --trajectory calls.jsonl \
  --response reply.txt --date YYYY-MM-DD --out results.jsonl
# 4. Aggregate with agent-eval:
python skills/agent-eval/scripts/score_eval.py results.jsonl
```

Rows use `score_eval.py`'s schema, with the check name as `category`, so its per-category breakdown shows which rule fails.

## Capturing a run

`claude -p "<prompt>" --output-format stream-json --verbose --strict-mcp-config --mcp-config mcp.json --permission-mode dontAsk --allowedTools "mcp__obsidian-vault__*" Skill` logs every assistant `tool_use` block, and its final `result` event carries the reply text. Point `mcp.json` at a scratch copy of `vault/` through `OBSIDIAN_VAULT_PATH`, with `--strict-mcp-config`, so the run can never reach a real vault. This was confirmed on one `learn_existing` run; it is not yet a script in this repo.

## Not done

- **No scripted end-to-end run.** The capture above works by hand, but no script wraps capture, grading and `score_eval.py`, and no case has been repeated enough to give a pass rate. Do not read a single pass here as evidence about the skill.
- **Answer quality is not graded.** Whether an `/ask` answer is grounded in the vault, and whether a `/learn` explanation is accurate, need a rubric-based judge; use `agent-eval`'s `run_judge.py`. Nothing here replaces that.
- **Single-turn only.** `/clean` is graded on "no delete before confirmation"; the confirm-then-merge path is not covered.
- **Small and synthetic:** 6 cases, one vault. Treat results as directional.
- **`ask_log_entry` only tests that `_ask_log.md` changed**, not that the entry names the question or that the operator refused to answer from general knowledge.
- **Every check has a unit test showing it can fail** (`scripts/test_check_operator_run.py`), but the checks are one reading of the rules in `SKILL.md`, not the rules themselves.
