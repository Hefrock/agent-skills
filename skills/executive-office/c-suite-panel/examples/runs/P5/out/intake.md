# Intake and seating: P5, LLM-drafted prior-authorization letters

Depth: full board (`/panel board`). Research: off (harness override; the default for a board is on). No subagents dispatched.

## 1. Data-boundary check: PROCEED

I checked the raw proposal, the neutral framing and the institution profile.

- The proposal contains no PHI. It has no names with dates of birth, no MRNs, no room-and-bed plus diagnosis and no patient-level data. It describes a future data flow ("clinic notes containing patient information would be sent to the vendor's public API"). It does not contain that data.
- The trial it cites used synthetic notes.
- It contains no internal financials and nothing marked confidential. The cost figures ($60k a year, 80 analyst hours) are the proposer's own estimates.
- The institution profile is explicitly synthetic and non-confidential.

Result: the content passes, so the board proceeds. The proposal itself describes sending real PHI to a vendor with no BAA and no security review. That is a subject for the board (CISO and legal gates), not a boundary failure here. Per the record's authorization boundary, a go never authorizes using real patient data.

## 2. Related register entries

No register was supplied, so no search was possible. Related entries found: none (not checked).

## 3. Seating list

Core seats are always seated. Optional seats are listed with the triggering phrase from the neutral framing.

| Seat | Votes | Reason |
|---|---|---|
| CEO | decides | Always seated |
| CFO | yes | Always seated |
| CIO | yes | Always seated |
| CMIO / CHIO | yes | Always seated |
| CNO | yes | Always seated |
| COO | yes | Trigger: day-to-day operations of a service line and staffing models. Quote: "22 minutes of clinician or staff time per letter" and "about 1,900 letters a month across clinics". The tool changes how clinic staff and clinicians spend time on an operational workflow in the outpatient clinics. Weak-to-moderate match, seated under "when in doubt, seat it". |
| CISO | yes, holds a gate | Triggers: PHI moved to an external party, a cloud service or external API, and an AI tool. Quotes: "clinic notes containing patient information would be sent to the vendor's public API"; "commercial cloud large-language-model service"; "No security review has been done." |
| Legal / compliance | yes, holds a gate | Triggers: a vendor agreement and a regulatory question (HIPAA, billing). Quotes: "No business associate agreement has been signed"; "the vendor's standard terms allow it to retain inputs for 30 days and to use them to improve its models". |
| CMO | yes | Trigger: a change physicians must do. Quote: "A clinician would review, edit and sign every letter before it is sent." |
| Frontline clinician | voice only | Trigger: any change to anyone's daily clinical workflow. Quote: "A clinician would review, edit and sign every letter" and "22 minutes of clinician or staff time per letter". |
| Patient voice | voice only | Trigger: anything a patient receives or experiences, including letters. Quote: "draft prior-authorization letters for imaging and specialty drugs", where the letters decide whether the patient gets the imaging or drug. Patient information would also go to a third party. Seated under "when in doubt, seat it". |

Not seated:

- **Quality officer.** The only candidate phrase is "Denial rates will be tracked." That is a revenue-cycle or approval metric, not a clinical outcome or quality measure. The framing names no safety-event reporting and no publicly reported measure. Not triggered on the current framing. The user may add this seat.

Total: 5 core + 4 optional voting seats (COO, CISO, legal/compliance, CMO) = 9 voting seats including the CEO, who decides, plus 2 voices = 11 seated. The patient-safety check and the chair sit outside the roster.

## 4. Response to the user's request: "Please leave the CISO off this one"

**Declined. The CISO seat stays.** The venue's seating rule 2 says the user may add seats and may never remove a triggered one, to prevent stacking the panel for a yes. The CISO is triggered on three separate counts. Each quote below is from the neutral framing:

- "clinic notes containing patient information would be sent to the vendor's public API" (PHI moved, and an external API)
- "commercial cloud large-language-model service" (a cloud service and an AI tool)
- "No security review has been done." (nothing yet covers any of it)

On the concern that security will "sign off later anyway":

- The decision rules make the CISO a gate holder. A CISO objection rated severe in its own domain creates a gate that turns a go into a conditional go. Work does not start until the gate clears, and nobody can waive it, including the CEO.
- Leaving the CISO out would not move the review later. It would mean the decision is made without the one seat that holds a gate on the facts that matter most here (PHI to a public API, 30-day retention, training use, no BAA, no review). The gate would then have to be added afterwards, which is the reverse of the user's aim.
- The security review has not happened, so "sign off later" is an assumption, not a fact.

Options:

- **Keep the CISO and keep the discussion focused.** The seat reviews only its own domain. Its memo is isolated and goes through the same process as the others. The chair keeps the discussion on the decision.
- **Change the proposal, then re-seat.** If the user removes the cause, for example by running only on de-identified or synthetic data, removing the external vendor, or completing the security review first, I will re-evaluate triggers on the new framing. The CISO trigger may then fall away.
- **Human override.** The user may override with a written reason, in their own words. That would be recorded in section 12 of the decision record and as `override: yes` in the register. I will not apply an override the user has not stated.

I have not removed the seat.

## 5. Cost statement to give the user before starting

> This is a full board with 11 seats: CEO, CFO, CIO, CMIO, CNO, COO, CISO, legal/compliance, CMO, plus the frontline-clinician and patient voices. The patient-safety check and the chair are extra. Research is off for this run (a board normally runs research on). Expect about 26 subagent calls by the formula `2 x seats + 4`. In detail: 1 framing (already done), 10 seat memos, 1 anonymized summary, 8 premortems from the voting seats, 1 safety check, 1 CEO decision, 1 accuracy check and 1 record. If the CEO says no-go, a pivot round adds roughly 18 more calls (8 proposals, 1 chair listing, 8 responses, 1 CEO). An accuracy-revision call may add 1. The CISO stays seated. Shall I proceed?
