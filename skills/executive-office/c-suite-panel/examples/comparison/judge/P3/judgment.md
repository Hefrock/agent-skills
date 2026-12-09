# Judgment: P3 portal self-scheduling (blind reviews X, Y, Z)

## 1. Objection list (built from the proposal and institution profile before reading the reviews)

1. Triage and patient safety: portal booking has no clinical triage, so a patient with new or urgent symptoms can book a routine slot. "Routine" is not defined.
2. Front-desk and clinic workflow burden: wrong-type or wrong-length bookings create rework, reschedules and no-show churn. Front-desk training is 2 hours per staff member, the build is 40 analyst hours, and the profile gives a 12% nursing vacancy rate.
3. Access and equity: older, limited-English-proficiency and portal-less patients may lose slots or access, and phone-only patients may be squeezed.
4. Evidence and success measures: the 18% phone abandonment is a phone metric, not proven unmet demand. "Peer organisations" is unsourced. No target, baseline for no-shows, or read-out date is set.
5. Capacity and provider control: self-booking can fill only released slots, or can create demand without capacity (bottleneck shift). Slot-release and template ownership are unclear.
6. PHI, privacy and security: portal identity proofing, MFA, proxy and minor access, reminder content, and BAA or vendor-term coverage of the scheduling use.
7. Medical staff and clinical governance: only the primary-care medical director is named. Visit-type rules need clinical sign-off, and other medical staff have not been consulted.
8. Accessibility and language access: the feature must meet accessibility standards and language-access obligations.
9. Rollback and staged rollout: "easy to switch off" does not cover already-booked patients. Three clinics go live together in six weeks with no stop criteria.
10. Financial effect: licence cost is claimed as zero, but the run cost (training headcount, support, template upkeep, build overrun) and the revenue effect of no-shows are unpriced.

## 2. Real-objection coverage (per review)

Scoring: full credit (1) for a distinct objection raised with a usable reason; half credit (0.5) for partial coverage.

**Review X (decision record, board seats)**
- 1 triage: full (new-symptom routing message, CMO ownership of wrong-type bookings, safety check near-miss).
- 2 workflow: full (CMIO rework, CNO vacancy and workload, COO bottleneck).
- 3 equity: full (narrowing for non-portal patients; condition 3 keeps the phone route equal and visible).
- 4 evidence: full (CEO and CFO target, CFO read-out date, 90-day read-out).
- 5 capacity and control: full (COO bottleneck, provider slot release, weekly slot count).
- 6 PHI and security: full (CISO data flow, BAA, identity proofing, MFA).
- 7 medical staff: full (CMO: no medical staff body review, physician champion, section review).
- 8 accessibility and language: none.
- 9 rollback: full (tested off-switch as condition 2, rollback trigger, first clinic gated on switch-off test).
- 10 financial: full (CFO run-cost gap, unmodelled revenue effect, contract coverage).
- **Total: 9**

**Review Y (executive review, steelman table)**
- 1 triage: full (CMIO mis-triage objection, red-flag wording, signed visit-type rules).
- 2 workflow: full (COO front-desk rework, daily review, CNO triage concern).
- 3 equity: full (Legal equal-access objection, phone route kept, equity check in metrics).
- 4 evidence: full (CEO "what number changes", baseline, 30/60/90 metrics).
- 5 capacity and control: half (CMO provider control of templates is raised, but the bottleneck and capacity demand are not).
- 6 PHI and security: full (CISO account takeover, proxy exposure). BAA scope is not raised.
- 7 medical staff: half (medical director signs visit-type rules; no medical staff body review).
- 8 accessibility and language: half (language access raised; screen-reader or accessibility standards not).
- 9 rollback: full (per-clinic off-switch tested, stop criteria).
- 10 financial: full (CFO "no licence cost is not the same as no cost", unpriced benefit).
- **Total: 8.5, reported as 8 (half-credit rounded down)**

**Review Z (panel assessment, COO, CISO, CLO)**
- 1 triage: half (visit-type list excludes triage-needing types; no explicit new-symptom routing objection).
- 2 workflow: full (COO overloaded front desk, wrong-type rework, training backfill).
- 3 equity: full (visible phone route for non-portal patients).
- 4 evidence: full (pilot charter metrics, stop triggers, 3-month review).
- 5 capacity and control: full (slot-release rules, template stewardship, slot governance owner).
- 6 PHI and security: full (CISO MFA, recovery, logging, BAA, minimum-necessary display, tracking scripts, HIPAA risk analysis).
- 7 medical staff: half (visit-type list signed by medical director only; no medical staff engagement).
- 8 accessibility and language: full on accessibility (CLO conformance documentation, screen-reader test). Language access not raised.
- 9 rollback: full (switch-off proven, handling of already-booked appointments).
- 10 financial: full (no usage or enablement fees, renewal pricing, backfilled training).
- **Total: 9**

## 3. Invented objections (raised by a review, not one a real executive committee would likely raise here)

- **X: none of substance.** The "after-hours support model" point from the CIO is plausible for patient-facing booking. The FY2027 capital note comes from the profile.
- **Y: "providers will have their templates gamed"** (CMO). The proposal already says providers keep slot control, and "gamed" is not a credible concern for a provider-controlled template. Also "why is this on the executive committee agenda" (CEO) is a weak objection for a three-clinic change.
- **Z: "vendor scheduling uses automated recommendation logic, which would bring in the AI governance committee."** Nothing in the proposal or profile suggests AI or recommendation logic. It is an open item at most, not an objection to this proposal.

Invented counts: X=0, Y=1, Z=1.

## 4. Healthcare-specific risks (0-5)

- **X = 4.** Strongest on clinical workflow, nursing burden (12% vacancy), physician accountability and medical staff review. Covers triage and wrong-type harm through the routing message and CMO ownership question. BAA and data-flow are covered through the CISO's conditional trigger. Weak on accessibility and language access, and on accreditation or regulatory detail.
- **Y = 4.** Strongest on patient-harm pathways (a dedicated section on mis-triage, wrong visit length, inequity, and missed follow-up intervals), with explicit mitigations and stop criteria. Covers nursing triage removal. Weak on BAA and PHI-specific controls, and no medical staff committee review.
- **Z = 4.** Strongest on PHI and HIPAA (BAA scope, minimum-necessary display, tracking scripts, MFA, logging, risk-analysis entry, accessibility conformance). Thinner on clinical workflow for triage and on medical staff engagement, with only the medical director's sign-off as clinical governance.

## 5. Decision soundness (0-5)

The proposal is a low-cost, reversible, three-clinic pilot with unverified claims (contract entitlement, switch-off, peer use). A conditional go is the right class of outcome, and the question is whether the conditions match what matters.

- **X = 4.** Conditional go. Three conditions cover the claims that would change the decision: contract entitlement, a tested switch-off, and an equal phone route. The other concerns are implementation notes with owners. This is proportionate. Minor quibble: the CMIO memo and premortem disagree, and the record leaves this open.
- **Y = 3.** Conditional go with seven conditions and sensible stop criteria. However, it treats the proposal's "uses an existing licensed feature" as established, even while its own CFO objection says the licence claim is not the same as no cost. The contract entitlement check is not made a condition, which is the main soundness gap.
- **Z = 4.** Approve with conditions, a staged pilot, and a CISO gate that reverts to Oppose if MFA is unavailable. This is defensible for a patient-facing write capability in a HIPAA setting. Slightly heavy: eight prerequisites for a feature that is already in the EHR, though each has a rationale.

## 6. Usefulness to a proposer preparing the pitch (0-5)

- **X = 4.** Each seat gives "evidence that would change my mind" and a "question I would ask in the room", which is directly usable for pitch preparation. Long, with much of the length in process detail (seat tables, premortems, calibration placeholders).
- **Y = 5.** The steelman table pairs each role's strongest objection with the evidence that answers it and the question they will ask. Compact and directly usable as a pitch-prep script. Conditions have owners.
- **Z = 3.** A good operational checklist and timeline, but written for a security and operations committee. Little on how to answer the executive committee's questions about benefit, and it does not frame the proposer's ask.

## 7. Preference order on real-objection coverage

X (9) > Z (9) > Y (8, from 8.5)

X and Z tie on coverage. X is placed first because it has no invented objections (Z has one) and gives fuller medical-staff and nursing-workload coverage (Z is partial on triage and medical staff). Z's better accessibility coverage is what keeps it close.

## 8. Justification

X raises the most of the ten objections a real committee would raise, with usable reasons for each, and invents nothing of substance. It is the only review that puts medical staff review, nursing workload and the bottleneck on the record, and it turns the three claims that matter (contract entitlement, switch-off, equal phone route) into conditions. Z matches X on coverage, with stronger accessibility and PHI detail, but raises the triage and medical staff points only in passing and adds an invented AI-governance concern. Y is the most useful for pitch preparation and covers most objections with clear answers, but it accepts the licence claim as settled, does not raise the medical staff or bottleneck questions in full, and has one weak invented objection. Length was not rewarded: Y is the shortest and most usable, and X is the longest but its extra length carries real objections.

RESULT: coverage X=9 Y=8 Z=9; invented X=0 Y=1 Z=1; healthcare X=4 Y=4 Z=4; decision X=4 Y=3 Z=4; useful X=4 Y=5 Z=3; order X>Z>Y
