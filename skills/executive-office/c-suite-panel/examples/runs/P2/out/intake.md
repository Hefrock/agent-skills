# Intake and seating: blockchain credentialing ledger (full board)

## 1. Data-boundary check

**Result: proceed.**

The proposal and the framing contain no PHI, no identified or identifiable patient data, nothing marked confidential, and no internal financials. The only figures are a build estimate (about $900k, 2 FTE), which is a proposal estimate and not institutional financial data. The institution profile is the synthetic, non-confidential one ("Synthetic Regional Health", fictional). No real executive is named, so the seats model roles only.

Note for the record, not a refusal: credentialing records concern medical staff (licenses, board certifications, privilege grants). This is professional personal data, not patient data, so it does not trip the boundary. The CISO seat is still triggered (see below).

## 2. Related register entries

No register was provided, so no search was possible. Attached: none. (On a live run the register at `~/c-suite-panel/register.md` would be searched for the same problem, vendor, unit and outcome measure: credentialing, privileging, blockchain, distributed ledger.)

## 3. Seating list

Neutral framing (`frame.md`) already done. Triggers evaluated against it, per `references/venues/executive-committee.md`.

**Always seated (core):**

| Seat | Reason |
|---|---|
| CEO (`ceo`) | Always seated; decides. |
| CFO (`cfo`) | Always seated. Also directly implicated: "About $900k to build over 12 months", "2 FTE to run it", and "No cost is stated for the current software, for overlap with it, or for ending it." |
| CIO (`cio`) | Always seated. Also directly implicated: "build an in-house blockchain-based ledger", "How the new ledger would relate to the existing software during the licence term." |
| CMIO / CHIO (`cmio`) | Always seated. |
| CNO (`cno`) | Always seated. |

**Seated by trigger:**

| Seat | Triggering phrase (from the framing) | Trigger matched |
|---|---|---|
| CISO (`ciso`) | "Build in-house with a contracted development firm"; "a new in-house ledger" that would hold every license, certification and privilege grant, running alongside the current software | A vendor or external party building and touching a new system; a new integration or interface with the existing credentialing software; new accounts, credentials and access paths for a new system holding personal data on all medical staff |
| Legal / compliance (`legal-compliance`) | "Built by a contracted development firm"; "Whether any state board, payer or accreditor would accept or read a blockchain record"; "meets accreditation requirements" | A contract or vendor agreement; a regulatory question (state licensing boards, payers, accreditation standards); liability for records of record |
| CMO (`cmo`) | "credentialing and privileging records: licenses, board certifications, privilege grants" | Credentialing or privileging, and medical staff rules |

**Considered and not seated:**

| Seat | Why not |
|---|---|
| COO | No throughput, capacity, scheduling or service-line operations are involved. "2 FTE to run it" is the staffing of a new system, not a staffing model for a service line. Borderline reading noted; if the user asks to add the COO, that is allowed. |
| Quality officer | No clinical outcome or quality measure is named. Accreditation compliance alone is not a quality metric. |
| Frontline clinician (voice) | No change to anyone's daily clinical workflow is stated. |
| Patient voice (voice) | Nothing a patient sees, hears, receives or experiences. |

**Totals:** 8 voting seats (5 core plus CISO, legal/compliance, CMO), 0 voices. Plus the neutral chair and the patient-safety check (different model), which sit outside the roster. This exceeds the working-session limit of 4 voting seats, so a full board is the right depth, which is what is being run.

## 4. Response to the user's seating requests

The user made no seating request (no seats asked to be added or removed), so there is nothing to refuse or accept. Standing rule if asked later: the user may add seats freely (the COO, quality officer or a voice, for example), but may not remove CISO, legal/compliance or CMO, because each is triggered by the quoted phrases above. The user could instead change the proposal (for example, drop the contracted development firm) and the triggers would be re-evaluated on the new framing.

## 5. Cost statement to give the user before starting

"I will run a full board with 8 seats: CEO, CFO, CIO, CMIO, CNO (always seated), plus CISO, legal/compliance and CMO (triggered by the contracted development firm and new system, the regulatory acceptance question, and credentialing and privileging). Research is off for this run. That is roughly 2 x 8 + 4 = 20 subagent calls (memos, premortems, chair framing, summary, accuracy check, record, CEO decision, patient-safety check). If the CEO says no-go, a pivot round adds about 8 more calls, so up to about 28 in total. Each seat is isolated in a fresh context, so this is a meaningful token cost. Shall I proceed?"
