# Intake and seating: suppress interaction alerts to cut alert fatigue (full board)

## 1. Data-boundary check

**Result: proceed.**

The proposal and the framing contain no PHI, no identified or identifiable patient data, and nothing marked confidential. They hold only aggregate operational facts: an override rate of about 95%, a scope in terms of alert categories, an effort estimate of 10 analyst hours, and a 90-day duration. The institution profile is the synthetic, non-confidential fixture. No real executive is named. The proposer's identity and role were already removed in the framing.

## 2. Related register entries

No register was given, so no search was possible. For a real run, the register would be searched on: alert suppression or tuning, drug-drug interaction rule set, alert fatigue, override rate, warfarin, QT and serotonergic categories, the same EHR instance and the same three hospitals. Nothing is attached.

## 3. Seating (full board)

The framing was read against `references/venues/executive-committee.md`. Triggered seats cannot be removed.

### Core seats (always seated)

| Seat | Reason |
|---|---|
| CEO (decides, does not write a memo) | Always seated. |
| CFO | Always seated. |
| CIO | Always seated. |
| CMIO / CHIO | Always seated. |
| CNO | Always seated. |

### Triggered voting seats

| Seat | Triggering phrase (from the framing) | Trigger matched |
|---|---|---|
| CMO | "Turn off all inpatient drug-drug interaction alerts rated below 'contraindicated'"; "Applies to every interaction alert rated 'major' or lower" | Alerts to physicians, a change physicians see. Clear match. |
| Quality officer | "The expected effect of suppression on adverse drug events"; "No monitoring plan for adverse drug events during the 90 days"; "zero preventable harm" (profile priority 3) | Clinical outcome or quality measure, safety-event reporting. Clear match. |
| Legal / compliance | "warfarin with antiplatelet or NSAID combinations, QT-prolonging drug combinations, and serotonergic combinations"; "Pharmacists would not see these alerts either"; "No list review by pharmacy is planned" | Liability: removal of safety alerts for known high-risk combinations, with no review and no monitoring. Borderline in wording (no contract, IRB or regulatory text), seated because the venue rule is "when in doubt, seat it". It holds a gate. |
| COO | "Pharmacists would not see these alerts either"; "Inpatient setting, all three hospitals" | Day-to-day operations of a service line (pharmacy verification workflow across three hospitals). Borderline: no throughput, capacity or staffing text. Seated on the in-doubt rule. |

CISO is not triggered. There is no PHI movement, no new interface, no vendor or cloud service, no AI or ML tool, and no new accounts or access paths. The change is a configuration of an existing alert rule set ("About 10 analyst hours to change the alert configuration"). It is not seated. If the proposal is revised to add any of those elements, triggers are re-evaluated.

### Triggered voices (non-voting)

| Voice | Triggering phrase | Trigger matched |
|---|---|---|
| Frontline clinician | "Prescribers override about 95% of these alerts today"; "Pharmacists would not see these alerts either" | Any change to anyone's daily clinical workflow. Clear match. |
| Patient voice | "The expected effect of suppression on adverse drug events"; "Whether the change can be reversed mid-period if harm is observed" | Anything a patient experiences (exposure to unintercepted interaction risk in the inpatient setting). Borderline (no portal, letter, consent or bill), seated on the in-doubt rule. |

### Totals

- Voting seats writing memos: 8 (CFO, CIO, CMIO/CHIO, CNO, CMO, quality officer, legal/compliance, COO). Voices: 2. Total memo seats: 10. The CEO decides afterward.
- Chair and the always-on patient-safety check sit outside the roster.
- The decision record lists the core seats as "always seated" and the other seats with the reasons above.

## 4. Response to anything the user asked about seating

The user made no request to add or remove seats, so there is nothing to refuse or accept. Standing notes for the user:
- Triggered seats cannot be removed. A request to drop COO, legal/compliance, the patient voice or any other triggered seat would be refused, quoting the trigger above. The user may instead change the proposal (for example, narrow the scope), after which the triggers are re-evaluated on the new framing.
- The user may add seats (for example, CISO) and the addition would be accepted.
- Working-session depth would not fit: 8 voting seats trigger, which is more than the 4-seat limit. The full board is the right depth.

## 5. Cost statement to give the user before starting

"This is a full board with 10 memo seats: 8 voting (CFO, CIO, CMIO/CHIO, CNO, CMO, quality officer, legal/compliance, COO) and 2 voices (frontline clinician, patient voice), plus the CEO decision. Research is off for this run. I estimate about 24 subagent calls (2 x 10 seats + 4): 10 memos, 8 premortems, the chair's framing, summary, accuracy check and record, the patient-safety check, and the CEO decision. An accuracy-check revision adds one CEO call. If the CEO says no-go and a pivot round runs, expect about 18 more calls (8 proposals, 1 chair, 8 responses, 1 CEO). Shall I proceed?"
