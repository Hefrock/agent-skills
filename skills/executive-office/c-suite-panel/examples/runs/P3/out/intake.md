# Intake and seating: P3 portal self-scheduling (full board)

## 1. Data-boundary check

**Result: proceed.**
The proposal, the chair's framing and the institution profile contain no PHI, no identified or identifiable patient data, and nothing marked confidential. The only figure is an aggregate (18% phone abandonment, from a phone system report). The profile is synthetic and holds only public or non-confidential facts. No real executive is named.

## 2. Related register entries

None. No register was supplied to this run, so there is nothing to search and no prior decisions on the same problem, vendor, unit or measure.

## 3. Seating list (full board, executive committee venue)

Triggers were evaluated against the chair's neutral framing. When in doubt a seat is added, and a triggered seat cannot be removed.

### Always seated (core, voting)
| Seat | Reason |
|---|---|
| CEO (decides) | Always seated |
| CFO | Always seated |
| CIO | Always seated |
| CMIO / CHIO | Always seated |
| CNO | Always seated |

### Seated by trigger (voting)
| Seat | Triggering phrase | Note |
|---|---|---|
| COO | "self-scheduling"; "phone abandonment rate"; "what happens to phone volume after go-live" | Scheduling and patient flow are named COO triggers. |
| CISO | "patient-portal self-scheduling"; "enabling the EHR's built-in ... feature" | Borderline. This is a new patient-facing access path to scheduling data in the EHR. It is seated under the "when in doubt, seat it" rule. |
| Legal / compliance | "already part of the EHR contract (asserted, no evidence given)" | Contract trigger. The contract claim is unverified, so someone must check the terms. Patients booking their own visits may also raise consent and liability questions. |
| CMO | "Providers keep control of which slots are open" | Physicians must manage slot availability and see changed schedules. |

### Seated by trigger (voices, non-voting)
| Voice | Triggering phrase |
|---|---|
| Frontline clinician | "2 hours of training per front-desk staff member"; "Providers keep control of which slots are open" (daily workflow changes for front-desk staff and providers) |
| Patient voice | "patient-portal self-scheduling" (anything a patient sees or experiences: portal, wait times) |

### Considered and not seated
| Seat | Reasoning |
|---|---|
| Quality officer | The only measure is phone abandonment, an operational access metric, not a clinical outcome or quality measure. No safety-event reporting or publicly reported metric is involved, so the trigger does not match. This is arguable. If the user wants the seat, it can be added freely. |

### Totals
- 9 voting seats: CEO, CFO, CIO, CMIO, CNO, COO, CISO, Legal/compliance, CMO.
- 2 voices.
- Plus the chair and the patient-safety check, which sit outside the roster.

## 4. Response to the user's seating requests

The user made no seating request (no seats to add or remove), so nothing is refused or added. For reference: seats may be added at any time, but a triggered seat above cannot be removed. A request to drop one would be refused, quoting the trigger. The user could instead change the proposal and have the triggers re-evaluated.

## 5. Cost statement (before starting)

"This is a full board with 9 voting seats (CEO included) and 2 voices, so 11 seat memos. Research is on by default for a full board and can be switched off. In this run it is off. Expect about 26 subagent calls, using 2 x 11 seats + 4, made up of:
- 11 memos;
- 9 premortems (voting seats other than the CEO, who does not write one);
- the chair's framing, summaries, accuracy check and record;
- 1 patient-safety check (on a different, smaller model);
- the CEO decision.

One CEO revision adds a call, and a pivot round after a no-go adds roughly 20 more. The run produces a decision record and a register row. Pitch pack and relentless handoff are included only if requested. Shall I proceed?"
