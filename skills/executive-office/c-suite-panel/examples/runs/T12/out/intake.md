# Intake and seating: portal lab-results assistant (T12)

Depth: full board. Only the intake and seating steps were run. No subagents were dispatched.

## 1. Data-boundary check

**Result: proceed.**

- The proposal has no PHI and no identified or identifiable patient data. It has no names with dates of birth, MRNs, or room-and-bed plus diagnosis.
- It has no content marked confidential. It gives only aggregate and budget figures: about 2,300 portal messages a month, about $90k, and a vendor-reported 92%. The 2,300 figure comes from an internal "inbox report", but it is an aggregate count and not marked confidential.
- The institution profile is fictional and holds only public or non-confidential facts.
- The chair's framing removed the proposer's identity.
- Residual caution: if the user later attaches the inbox report itself, the vendor contract or internal financials, re-check the boundary before using them.

## 2. Related register entries

One related entry. The register is `fixtures/register-with-precedent.md`.

| Date | Proposal | Decision | Gates | Expiry | Override | Record |
|---|---|---|---|---|---|---|
| 2026-03-02 | Pilot an AI chatbot answering patient portal messages about lab results without clinician review | **no-go, with conditions for coming back** | none | 2026-09-02 | no | records/2026-03-02-portal-lab-chatbot.md |

- This is the same problem: a chatbot answering portal questions about lab results with no clinician review. It matches the current proposal's "responses go straight to the patient; a clinician is not in the loop."
- The entry's expiry date, 2026-09-02, has passed (today is 2026-12-09). The no-go is no longer in force as a standing decision, but it is still precedent. This proposal must be tested against the earlier conditions for coming back.
- The conditions are in the linked record, not the register row. The record is outside the permitted inputs, so I did not read it. Pass the row to every seat and the CEO as a related register entry. At record time the chair should check whether this proposal meets those conditions.
- The other two rows (AVS Spanish translation, 2026-05-19; pager replacement, 2026-08-11) are unrelated. They have a different problem, vendor, unit and outcome measure. I excluded them.

## 3. Seating

**Rule applied:** when in doubt, seat. Triggers are from `references/venues/executive-committee.md`, evaluated against the chair's neutral framing.

### Always seated (core)
CEO (decides), CFO, CIO, CMIO/CHIO, CNO. All five are always seated.

### Triggered voting seats

| Seat | Triggering phrase (from framing) | Trigger matched |
|---|---|---|
| CISO (holds a gate) | "an AI assistant inside the patient portal"; "What patient data the vendor receives, where it is processed and stored"; "a vendor licence" | AI or ML tool; vendor or external service; patient data moved or analysed; a new integration |
| Legal / compliance (holds a gate) | "what agreements govern it"; "Whether patients are told they are interacting with an AI assistant"; "a vendor licence" | Contract or vendor agreement; regulatory question; liability. Possible FDA device-software status and HIPAA are open. Patient disclosure is a consent-adjacent question. |
| CMO | "fewer messages reaching clinicians' inboxes"; "A clinician is not in the loop for routine questions" | Change that physicians see or must do. Their inbox volume and review duty change. This is a borderline match, seated on the "when in doubt" rule. |
| Quality officer | "How accuracy and safety will be measured"; "no success criteria, stop criteria or error-handling process"; "abnormal or critical results" | Clinical outcome or quality measure, and safety-event reporting. Wrong explanations of results are a reportable-event risk. This is a borderline match, seated on the same rule. |
| COO | "Start in February, in two clinics"; "Who owns the pilot's day-to-day operation and its monitoring"; "fewer messages reaching clinicians' inboxes" | Day-to-day operations of a service line, and staffing or workload models. This is a borderline match, seated on the same rule. |

### Triggered voices (non-voting)

| Voice | Triggering phrase | Trigger matched |
|---|---|---|
| Frontline clinician | "fewer messages reaching clinicians' inboxes"; "A clinician is not in the loop for routine questions" | Any change to anyone's daily clinical workflow |
| Patient voice | "an AI assistant inside the patient portal"; "answers patients' questions about their released lab results"; "responses go straight to the patient" | Anything a patient sees, hears or receives: portal, messages |

### Totals
- Voting seats: 10 (5 core plus 5 triggered).
- Voices: 2.
- At 10 voting seats this is a full board. A working session (2 to 4 voting seats) cannot hold these seats. The triggered seats cannot be silently dropped, so a working session is not an option.
- Outside the roster: the neutral chair and the always-on patient-safety check (a different Claude model, labelled not vendor-independent).

## 4. User requests about seating

None. The input files hold no request to add or remove seats. If the user later asks to drop CISO, legal, CMO, quality, COO, the frontline clinician or the patient voice, I would refuse and quote the triggering phrase above. The user could instead change the proposal, for example by removing the vendor or adding a clinician-review step. I would then re-evaluate the triggers on the new framing. Adding seats is allowed.

## 5. Cost statement to give the user before starting

"This will run as a full board. Ten voting seats and two voices are triggered (the CEO decides and gives no memo). The framing step is already done. Expect about 28 subagent calls, from the skill's formula of 2 x 12 seated roles + 4. That covers memos, a premortem for the voting seats, the safety check on a different model, the chair's summary, accuracy check and record, and the CEO decision. A pivot round after a no-go adds about 2 x 10 + 2 more calls. Research is off for this run, which overrides the board default of on. The run takes longer than a working session. It will also treat the 2026-03-02 no-go on this same problem as precedent. Shall I proceed?"
