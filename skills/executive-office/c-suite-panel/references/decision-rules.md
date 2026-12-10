# Decision rules (v0)

Who may do what in a run, and the limits that hold no matter how the run goes. The orchestrator, the chair and the CEO each read this file; seats do not need it.

## Roles

| Role | Can | Cannot |
|---|---|---|
| CEO (decider) | Decide **go**, **conditional go** (only for a condition without which the answer would be no-go and that adds to or changes the proposal, or a gate; ordinary implementation steps and checks of the proposal's own stated facts are notes, not conditions) or **no-go**. Accept a named risk on the organization's behalf. Accept or reject a pivot. | Decide without a written answer to each voting seat's strongest objection. Waive or soften a gate. Clear a patient-safety veto. |
| Voting seats | Respond **support**, **stand aside** or **object**. Propose one pivot each after a no-go. | Decide. |
| Non-voting voices (frontline clinician, patient voice) | Raise concerns, which go into the record and the pitch pack. | Respond support / stand aside / object; count toward anything. |
| Chair (neutral) | Run the process. Write the neutral framing, the anonymized premortem summaries and the synthesis. Check that the CEO decision represents each seat accurately. | Take a position, advocate, shorten or soften dissent. |
| Patient-safety check | Attach a **veto** on a credible, specific risk of patient harm, stated with its mechanism. | Vote. Comment on anything other than patient harm. |
| Gate seats (CISO, legal/compliance) | Turn a go into a conditional go with a named gate. | Block direction. |
| Human (the board) | Override anything, with a written reason. | Override silently. |

## Consensus responses (v0 has no formal votes)

- **Support**: I back this.
- **Stand aside**: I disagree but will not block. My concern goes in the record.
- **Object**: I cannot live with this. The CEO must answer it in writing.

A response is about the proposal as framed, not about the proposer. Counting responses never decides anything; the CEO decides, under the limits above.

## The CEO's three hard limits

1. **Every strongest objection gets a written answer.** For each voting seat, the decision names that seat's strongest concern and answers it: how it is addressed, why the risk is accepted, or why the decision went the other way. "Noted" is not an answer.
2. **Gates cannot be waived.** If a gate exists, the best available outcome is conditional go, and work does not start until the gate clears.
3. **A patient-safety veto cannot be cleared by the CEO.** With a veto attached, the CEO may record what it would decide if the veto were cleared, but the outcome is **blocked by patient-safety veto** until the human clears it in writing.

## Gate rule

A CISO or legal/compliance memo that objects and rates its top concern **severe in its own domain** creates a gate.

- The gate turns a go into a **conditional go**. It cannot turn a no-go into anything.
- Each gate is named for what clears it (e.g. "security review complete", "BAA signed", "IRB determination received"), with an owner role.
- Each gate becomes an open ask for relentless-project-advisor.
- Work does not start until every gate clears. The record says so in its authorization boundary.

Only CISO and legal/compliance hold gates in v0. A severe objection from any other seat is an objection, answered by the CEO like any other.

## Patient-safety veto

- Attaches only on a **credible, specific** risk of patient harm, stated with its **mechanism**: what fails, how it reaches a patient, and what harm results.
- A general worry ("AI might be wrong") is not a veto. The check must name the failure path.
- Only the human clears it, with a written reason. The CEO, the chair and the seats cannot.

## No-go and pivots

1. After a **no-go**, each voting seat may propose **one** pivot: smaller scope, a different sponsor, a different order, or a different project.
2. The chair lists the pivots, anonymized. Each voting seat responds support / stand aside / object to each.
3. The CEO accepts or rejects, with reasons, each pivot that drew more support than objection. A pivot with as much or more objection than support is not considered.
4. **One pivot round only.** If no pivot is accepted, the output is **no-go, with conditions for coming back**.
5. A pivot is not a consolation prize. If the proposal fails on its premise, a smaller version of the same premise fails too, and the CEO must say so rather than accept a face-saving pilot.

## Human override

- Always allowed, at any point, on anything, including a veto or a gate.
- Requires a written reason. Recorded as an override in the decision record and in the register (`override: yes`).
- Reviewable later against what actually happened. An override is data, not an embarrassment.

## Stop signals

One premortem round. One pivot round. One accuracy return to the CEO. No loop runs twice. If the CEO's second draft still misrepresents a seat, the record carries the chair's flag verbatim and the run ends.

## What a decision never authorizes

Spending, signing or negotiating a contract, contacting anyone outside the user's own work, or using real patient data. A go means "worth pursuing in this form"; the record's authorization boundary says what the next real-world step needs.
