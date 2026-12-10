PANEL ASSESSMENT: Virtual Nursing Program for Fall-Risk Patients (P1)
Assessment ID: PA-20261209-001
Date: 2026-12-09 00:00 UTC
Decision Type: Operational (secondary: Compliance/Risk, Technical, Financial)
Tier: 2 (Working Session)
Decision Mode: Guardian (Regulated Industry archetype default; escalation bias Conservative)


ISSUE SUMMARY

Nursing leadership proposes a 6-month virtual nursing pilot on three med-surg units: 8 FTE of experienced nurses watch fall-risk patients through in-room cameras and two-way audio from a central station, at about $1.1M for the pilot and about $1.6M a year afterward, funded from operating budget, starting next quarter. The goal (41 injury falls a year, a "zero preventable harm" priority) is legitimate. The key tension is that the proposal treats as afterthoughts the things that decide whether it is safe, lawful and worth paying for: backfill at a 12% vacancy rate, bedside response, patient consent and recording law, union bargaining, vendor terms, and a pilot that can actually measure its effect.


ACTIVATED DOMAINS

| Domain | Rationale |
|--------|-----------|
| COO | Primary domain: workforce and care-delivery redesign (8 RNs off the floor, escalation workflow, nurse-call integration, vendor/procurement). |
| CISO | Required by the Regulated Industry archetype: patient-room video/audio in a vendor-managed cloud and a new networked device fleet are a direct HIPAA security surface. |
| CLO | Required by the archetype: consent and state recording law, union position, vendor liability and BAA, standard of care for remote assessment. |
| CFO | Unbudgeted recurring operating spend against a 2% margin target; hidden costs (backfill, integration, escalators, exit terms). |

CEO auto-routed. CAO, CTO, VP Delivery, VP Sales and CSO were excluded to stay within the Tier 2 cap; their concerns were assigned to the COO (staffing, integration, quality), CLO (labor) and COO/CFO (the evidence gap on the vendor's 40% claim).

Synthesis methodology: all four executive summaries read. Every domain returned "Approve with Conditions", so no opposing positions on a shared risk dimension were found and no conflict-triggered deep-dive was required. Deep-dive trigger: None -- no conflicts detected. Because each domain stated it would Oppose the proposal as submitted, the full conditions sections were read for all four to build the guardrails below. That reading was for the conditions only, not to settle a conflict.


DOMAIN RECOMMENDATIONS

CLO -- Legal and Regulatory
  Recommendation: Approve with Conditions (pilot only; opposes the next-quarter start and unreviewed vendor terms)
  Confidence: Medium (Legal Risk Rating: High)
  Key Finding: In-room video and two-way audio raise state recording and all-party consent questions that a BAA does not cure, and the camera use is likely a mandatory subject of bargaining if a labor agreement covers these units. Neither can be fixed once the pilot is running.
  Primary Risk: Unlawful capture or defective consent (roommates, visitors, patients lacking capacity), or an unfair labor practice charge that halts the pilot. Also duty-assumption negligence once patients believe they are being watched.
  Primary Opportunity: A documented, authorized approval path and consent model that the next patient-safety technology can reuse.

CFO -- Financial Stewardship
  Recommendation: Approve with Conditions (would oppose as submitted)
  Confidence: Medium on direction, Low on magnitude
  Key Finding: On the proposal's own numbers the program does not pay back. At the vendor's 40% claim the cost is about $98K per injury fall avoided, and $195K-$390K at a more defensible 10-20%. True recurring cost is likely $2.0M-$3.0M a year once backfill, integration and escalators are included. The $1.1M and $1.6M figures do not reconcile.
  Primary Risk: The pilot turns into a $1.6M+/yr commitment through lock-in or default, on evidence that a 6-month, 41-event pilot cannot provide (about 1.4 sigma for a true 40% effect).
  Primary Opportunity: Nurse retention and displaced sitter spend as real cash offsets, and pricing leverage now, while the vendor wants a reference site.

COO -- Operations
  Recommendation: Approve with Conditions (would oppose as submitted)
  Confidence: Medium
  Key Finding: A camera detects a fall but does not prevent it. Without a staffed, timed bedside response and working nurse-call integration, the program moves risk around rather than removing it. It also pulls 8 experienced RNs off the floor at 12% vacancy with no backfill plan.
  Primary Risk: A net loss of bedside staffing and response capacity on the very units meant to benefit. Also new hazards: monitoring lapses during video education, unmonitored downtime, and in-room carts as trip and egress hazards.
  Primary Opportunity: A staged one-unit pilot with a matched control would give real data on response time, workload, acceptance and retention at much lower exposure.

CISO -- Information Security
  Recommendation: Approve with Conditions (would oppose a next-quarter start)
  Confidence: Medium (Risk Rating: High)
  Key Finding: The proposal contains no security design for a new class of highly sensitive PHI (patients in their rooms, including undress) held in a third-party cloud. The controls needed are standard and achievable, but they must be in place before go-live and cannot be retrofitted.
  Primary Risk: Insider or vendor viewing of patients without authorization, unapproved recording or secondary use (model training), and a compromised or failed nurse-call integration that suppresses alerts.
  Primary Opportunity: Live-view-only with no storage is both the safest and the cheapest configuration to defend, and it sets a template for patient-facing monitoring and AI governance.


KEY AGREEMENTS AND DISAGREEMENTS

Agreements:
- The proposal is not approvable as submitted. All four domains would oppose it in its current form and approve only a re-scoped pilot gated on prerequisites. The next-quarter start date is infeasible in every domain.
- Scope must shrink and be staged: one unit (the CISO and COO want live view only and a matched control unit), pre-registered success criteria and stop rules, and an acknowledgement that 6 months on 41 baseline events cannot prove a 40% effect.
- The vendor contract decides whether the pilot is reversible. It needs a pilot-only term, no auto-renewal, termination for convenience, a BAA with no secondary use or training, certified deletion, and defined hardware ownership. The $1.6M/yr continuation is a separate future decision. Union position, patient consent and nurse-call integration are gating items before spend, not discoveries made during the pilot.

Disagreements:
- The disagreements are about emphasis, not position. Recording and retention are a values-based tension. The CISO (and CLO privacy) want live view only with no storage. The CLO's litigation view notes that no footage loses defense evidence and invites spoliation arguments. The CISO notes that the vendor features behind the 40% claim may require exactly the recording and cloud analytics being prohibited, so the evidence may not transfer to the safe configuration.
- Whether it is worth it is partly factual and partly values-based. The CFO finds that the cash case fails at any plausible effect size. The COO and CLO weigh the non-cash harm of 41 injury falls and the legal non-neutrality of doing nothing. The question can be resolved with local data: the actual cost of the 41 falls, current sitter spend and turnover cost.
- Staff monitoring metadata. The CISO wants full logging of every view, while the CLO and labor considerations require a rule that footage and access logs are not used for staff discipline. These can be reconciled, but only if they are designed together.


CEO SYNTHESIS

Under Guardian mode, and with all four skeptic domains converging, the decision is: do not approve the proposal as submitted, and do not start next quarter. I authorize preparation of a smaller, stage-gated pilot, with no money committed and no camera placed in a patient room until every prerequisite below is met.

The pilot is one unit with a matched control unit. It runs live view only, with no recording, and uses fewer than 8 FTE with funded backfill. It requires a written alert-to-bedside response standard and nurse-call integration demonstrated in test, so that loss of the feed never reduces bedside alerting. Before any spend, the following must be in place: a state-law opinion on recording and consent, a consent model with a no-penalty opt-out, the union position confirmed and any bargaining completed, and an executed BAA and pilot-only contract on the CFO, CLO and CISO terms. The Finance-signed cost model must reconcile the figures and name both the operating-budget source and the offset.

The approval path must be confirmed in writing: the AI governance committee if it has jurisdiction, otherwise the executive committee, with a named executive signing the privacy and security risk acceptance.

The risk I accept is the opportunity cost: falls continue on these units for the months the prerequisites take. Interim fall-prevention measures, including the costed sitter option, should run in the meantime. The post-pilot $1.6M+/yr is explicitly not approved and returns as a separate decision.

Most Determinative Perspective: COO, because whether a remote camera changes outcomes depends on staffed bedside response, backfill and integration, and the other domains' conditions (legal, security, financial) presuppose that operating model works. The CLO's consent and bargaining findings are a co-equal gate on timing. This would shift to the CLO if the state-law opinion finds audio capture cannot be made lawful, or to the CFO if local data puts true recurring cost above $2.5M/yr with no offset.


RECOMMENDED NEXT STEPS

- Obtain a state recording and consent law opinion, confirm the union position and labor agreement, and check virtual-nurse licensure and FDA status of any analytics: CLO -- 30 days
- Get from the vendor a data flow diagram, written answers on recording, cloud analytics, subprocessors and support access, SOC 2 Type II, a penetration test summary and a draft BAA. Non-response disqualifies the vendor: CISO with Procurement -- 30 days
- Build the full 3-year cost model with backfill sourcing, reconcile the $1.1M and $1.6M figures, and pull local data (cost of the 41 falls, sitter spend, turnover cost on the three units). Name the funding source and offset: CFO -- 45 days
- Design the staged pilot: one unit plus a control, response standard and watch ratio, monitoring separated from education, backfill plan, downtime fallback, cart and central-station readiness, pre-registered success and stop criteria. Cost the sitter option alongside: COO with Nursing and Quality -- 60 days
- Confirm the decision authority (AI governance committee jurisdiction or executive committee) and the named risk owner: CEO -- 14 days
- Obtain one competing quote and two independent reference sites, and negotiate pilot-only terms with no auto-renewal: COO Procurement with CLO and CFO -- before signature
- Re-convene the panel for a go/no-go once the prerequisites are complete. The start date follows condition completion, not the calendar: CEO -- on completion


ESCALATION NOTE

Not escalated now. No full-activation threshold is triggered: the pilot is time-limited, the headcount share is small, market position is unchanged, there is no existential financial risk, and there is a clear primary domain. With a Conservative escalation bias, the following tripwires move this to Tier 3 if any fires:
- The union formally opposes, or required bargaining cannot finish before the start.
- The vendor will not accept the BAA, no-recording, secondary-use or exit terms, or the contract carries multi-year lock-in.
- The state-law opinion finds audio capture cannot be made lawful within the room design.
- The fall-reduction claim depends on recording or cloud analytics that have been prohibited.
- Nurse-call integration cannot be shown to fail safe.
- The AI governance committee asserts jurisdiction on a timeline the pilot cannot meet.
- True recurring cost exceeds $2.5M/yr.

Recommended Escalation (conditional): /deliberate guardian: virtual nursing program for fall-risk patients
Additional Domains for Tier 3: CAO (workforce absorption, union relations), CTO (nurse-call and EHR integration), CSO (independent evidence on virtual nursing efficacy beyond the vendor case study).

Mode comparison note: given the thin evidence and the question of recoverable downside, an Analyst or Sentinel pass would be a useful comparison. Analyst would likely land on "defer pending local data and independent evidence". Sentinel would weight the CLO's consent and bargaining objection most heavily.
