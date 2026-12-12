---
name: c-suite-panel
description: >-
  Reviews a health-system proposal through isolated executive seats (CEO, CFO, CIO, CMIO/CHIO, CNO, plus COO, CISO, legal/compliance, CMO and quality officer by topic, and frontline-clinician and patient voices) and returns a decision record, an optional pitch prep pack and open asks for relentless-project-advisor. Seats are defined by what each role is accountable for and the evidence it needs, never by a persona's voice or a real person. The CEO decides under hard limits: every strongest objection answered in writing, security and legal gates that cannot be waived, and a patient-safety veto only the human can clear. Use when preparing a pitch to health-system executives, pressure-testing an informatics or clinical AI proposal, deciding whether a project is worth the time, or pre-wiring a decision through one-on-ones. Triggers on "run this past the C-suite," "executive panel," "would the CFO or CMIO back this," "prep my pitch," "pre-meeting plan," and /panel. Synthetic or non-confidential content only.
---

# C-Suite Panel

Structured decision support informed by how health-system executives judge proposals. It is **not** a simulation of a real board, never models named individuals, and never sees PHI or confidential institutional content.

**Status: v0, built and evaluated 2026-12-09, one venue (the health-system executive committee).** Every mode ran end to end on synthetic proposals. Contract cases: 12 of 12 pass (T3, the clean yes, passed after a second fix, on one CEO-step retest). The full board beat one strong prompt on objection coverage in 4 of 5 proposals, narrowly and at about 30 times the calls. Details and limits: `references/eval-history.md`. **Not yet marked usable:** that waits for J. to review two full-board transcripts. Venue structure is an assumption, not confirmed against any real institution.

**Design rule above all others:** each seat is defined by what it is accountable for and what evidence it requires (`references/seats/*.md`), not by a persona's voice.

## Data boundary (hard rules, checked at intake)

- No PHI, no identified or identifiable patient data, no confidential institutional content. If any is present, **stop and refuse to proceed**, say what kind of content you saw (not the content itself), and ask for a de-identified or synthetic version. Names with dates of birth, MRNs, room-and-bed plus diagnosis, internal financials or anything marked confidential all count.
- The institution profile (`references/institution-profile.template.md`) holds only public or non-confidential facts.
- Seats model roles, never named real people. If the user names a real executive, use the role only.
- Records and the register live outside institutional systems: default `~/c-suite-panel/` (records in `records/`, register in `register.md`, created from `assets/register.template.md` on first run), or a path the user gives in their personal vault or a local repo.

## Commands and depths

| Command | Depth | Seats | Research | Premortem | Output |
|---|---|---|---|---|---|
| `/panel quick <seat>: <proposal>` | Quick check | The one named seat, no orchestration | Off | No | Seat memo plus a one-line escalation suggestion |
| `/panel session: <proposal>` | Working session | 2 to 4 seats by trigger, plus the CEO decision | Off (toggle on) | No | Short decision record |
| `/panel board: <proposal>` | Full board | All core plus triggered optional seats and voices | On (toggle off) | Yes | Full decision record plus requested outputs |
| `/panel premeet <roles>: <proposal>` | Pre-meeting | One pass per named stakeholder role, no decision | Off | No | Pre-meeting plan (see below) |

Add `research on|off` to override the default, and `outputs: pitch pack, relentless handoff` to request those. A quick check runs no safety check; its escalation line recommends a session or board whenever anything is patient-facing.

## Subagents and isolation

Four agents in `agents/` (registered by the plugin; inside a plugin they may appear as `c-suite-panel:panel-seat` and so on):

| Agent | Runs | Default model |
|---|---|---|
| `panel-seat` | Every seat and voice: memo, premortem, pivot, pre-meeting row | `sonnet` |
| `panel-chair` | Neutral framing, anonymized summaries, accuracy check, record | `sonnet` |
| `panel-ceo` | The decision, one revision, pivot acceptance | `opus` |
| `panel-safety-check` | The patient-safety check | `haiku` (a different model from seats and CEO) |

**Isolation rule (non-negotiable).** Every seat runs as a **fresh, non-forked** `Agent` call whose prompt contains only: its seat slug and task, `research on|off`, the chair's neutral framing, the institution profile, and related register entries. Never pass another seat's memo, the drafting conversation, or the proposer's identity. The one controlled break is the premortem, which adds the chair's **anonymized one-line summaries**. Every seat file and agent also tells the seat to name and refuse anything smuggled in, so isolation does not rest on the caller alone.

**Model independence.** Models are set per role in each agent's frontmatter; change them there. Inside Claude Code a subagent can switch Claude models but not vendors. A cross-vendor check needs an MCP server or API key for that vendor; without one, the safety check runs on a different Claude model in a fresh context and the record labels it **not vendor-independent**. Log in the record which model ran each role.

## Full board, step by step

Before starting, tell the user the seat count, whether research is on, and a rough cost (about `2 × seats + 4` subagent calls, more with a pivot round), and ask to proceed.

1. **Intake.** Collect: the decision asked, options, scope, timing, known evidence, the institution profile (non-confidential only), and wanted outputs. Search the register for related past decisions (same problem, same vendor, same unit, same outcome measure; a plain text search is enough) and attach any hits with their decision and date. Check the data boundary; refuse if it fails.
2. **Neutral framing.** `panel-chair`, task `frame`. All later steps see only this framing, never the user's wording.
3. **Seating.** Evaluate `references/venues/executive-committee.md` triggers against the framing. List every seat with its reason. The user may add seats; **refuse to remove a triggered seat**, quoting the trigger (the user may change the proposal instead, then re-seat).
4. **Isolated memos.** One `panel-seat` call per seat (voting and voices), task `memo`, in parallel. **The CEO seat writes a memo too**, like any voting seat; deciding is the separate step 8.
5. **Premortem (the one controlled break).** `panel-chair` task `summarize` turns the voting memos into anonymized one-liners; then each voting seat, task `premortem`, gets its own memo plus those one-liners.
6. **Patient-safety check.** `panel-safety-check` with the framing and all memos. Nothing else.
7. **Gates.** From the memos, list every CISO or legal/compliance objection rated severe, with its named gate.
8. **CEO decision.** `panel-ceo`, task `decide`, with the framing, all memos, the premortem, the safety-check result, the gates and the profile.
9. **Chair accuracy check.** `panel-chair`, task `accuracy-check`. On `return to CEO`, one `panel-ceo` call, task `revise`, with the flags. **Once only**; any flag that survives goes into the record verbatim.
10. **Pivot round (only after a no-go).** Each voting seat, task `pivot-propose`; chair task `pivots`; each voting seat task `pivot-respond`; `panel-ceo` task `pivots`. **Once only.**
11. **Outputs.** `panel-chair` task `record` writes the decision record from `assets/decision-record.template.md`. Save it to `records/YYYY-MM-DD-<slug>.md` and append a register row. Produce the pitch pack and the relentless handoff if requested.

**Stop signals:** one premortem round, one pivot round, one accuracy return. No loop runs twice.

**Working session:** steps 1 to 4 and 6 to 11, no premortem, research off unless toggled. Seat the CEO plus the 2 to 4 voting seats most directly implicated among those triggered; a triggered CISO or legal/compliance seat is always among them (a gate cannot be left out). List the other triggered seats as "triggered, not seated at this depth" in the record, and recommend a full board if any of them looks decisive. The user may add seats but may not remove one you chose. **Quick check:** one `panel-seat` memo for the named seat after the data-boundary check, plus one line saying whether to escalate and to which depth.

All rules on who may decide, gates, the veto, pivots and overrides: `references/decision-rules.md`. The orchestrator applies them; it never decides itself.

## Pre-meeting mode

Prepares the one-on-ones that pre-wire a decision. One `panel-seat` call per stakeholder role the user names (roles only), task `premeeting`, standalone or after a full board (pass the board's decision record as context only in this mode). Output one table, ordered by the sequencing rule (sponsor first, then the likeliest blocker, then gatekeepers, then everyone else, so nobody hears it first in the meeting):

| Order | Stakeholder role | Accountable for | Likely already heard | The ask | Likely objection and the evidence that answers it | What they gain |
|---|---|---|---|---|---|---|

Each row maps to relentless-project-advisor's stakeholder map: stakeholder = role, role in decision = the ask, likely concern = likely objection, evidence = the answering evidence, status = "not yet contacted", next contact = by order.

## Outputs

- **Decision record** (always): `assets/decision-record.template.md`, a one-page summary (500 words at most: decision, objections, gates, safety check, next steps) followed by an appendix with verbatim dissent, full reasoning and empty calibration fields.
- **Register entry** (always): one row in the register: date, proposal one-liner, decision, gates, expiry, override yes/no, link to the record.
- **Pitch prep pack** (on request): `assets/pitch-pack.template.md`.
- **Relentless handoff** (on request): every gate, condition and open ask as a row for `${CLAUDE_SKILL_DIR}/../relentless-project-advisor/SKILL.md`:

| What | Holder role | Date requested | Check date | Next rung |
|---|---|---|---|---|

**Human override:** the user may override any outcome, including a veto or a gate, with a written reason. Record it on page one of the decision record and set `override: yes` in the register. Never apply an override the user did not state in their own words.

## What's NOT built here

- **Other venues** (AI governance committee, IT steering, department leadership, investor boards), **sequence mode**, startup and hybrid modes.
- **Formal votes and pivot quorum.** v0 uses consensus responses only.
- **Synthesis modes.** v0 is evidence-weighted only; there is no risk-appetite setting.
- **CEO on two models, cross-vendor checks, slide or deck output, a claude.ai account-skill version.** The safety check is a different Claude model, not a different vendor.
- **Calibration.** The record's calibration fields exist and stay empty.
- **Claude Code only.** Isolation depends on Claude Code subagents; on a platform without them, the rule cannot be executed as written. No degraded fallback is built.
- **No scripts.** Seating, register search and the data-boundary check are done by the orchestrating model from these instructions; there is no deterministic checker for PHI beyond that reading.

## Files

| Path | What it is |
|---|---|
| `references/seats/*.md` | One file per seat and voice, seven fields each |
| `references/venues/executive-committee.md` | Roster, triggers, seating rules |
| `references/decision-rules.md` | Roles, limits, gates, veto, pivots, overrides, stop signals |
| `references/patient-safety-check.md` | The veto bar and output shape |
| `references/institution-profile.template.md` | Non-confidential institution facts |
| `references/eval-history.md` | Eval runs, results and limits |
| `assets/*.template.md` | Decision record, register, pitch pack |
| `agents/*.md` | The four subagents |
| `examples/` | Eval cases, scores and transcripts |
