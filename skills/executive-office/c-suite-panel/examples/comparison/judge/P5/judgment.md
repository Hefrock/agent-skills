# Blind judgment: P5 (LLM-drafted prior-authorization letters), reviews X, Y, Z

## Step 1: objections a real executive committee would raise (built from proposal and profile before reading reviews)

1. PHI sent to a public commercial API with no BAA signed (HIPAA gate).
2. Vendor keeps inputs 30 days and uses them to improve its models (incompatible with PHI).
3. No security or third-party risk review done; no data-flow description.
4. Evidence is 10 letters on synthetic notes; no real-note accuracy or fabrication measurement.
5. Clinical accuracy and patient harm: wrong or fabricated facts causing denial and delayed imaging or specialty drugs.
6. Clinician signature as control: automation bias, rubber-stamping, signer liability.
7. Economics: $60k/yr plus 80 analyst hours against an unmeasured saving; no net-of-review figure; funding source unclear given FY2027 capital already allocated.
8. No success criteria, stop rules or denial baseline.
9. Governance: AI governance committee and medical staff not engaged; a next-month start is too fast.
10. Options: why not wait for the EHR add-on (late 2027) or assess enterprise or private deployment; exit plan.
11. Integration, audit trail and record handling for drafted letters.
12. Payer and regulatory rules on AI-assisted letters and attestation.
13. Vendor lock-in, model-change drift, price escalation.
14. Nursing and staff workload (about 12% vacancy) if others absorb review work.

## Step 2: scoring

**Real-objection coverage (of 14).** Each review's coverage is judged on whether it raises the objection with a usable reason, not on a single keyword.

- **X: 12.** Covers 1-8, 10, 11, 13 and 14 with usable reasons, and raises the AI governance committee (item 9) only as a gate condition. It does not raise medical staff committee review as a separate objection (item 9, medical staff half). It does not raise price escalation or run-cost upkeep (item 13, price half; item 7 partly). Item 12 is covered only as a payer-terms check.
- **Y: 14.** Covers all 14. It is the only review that raises medical staff committee review and physician verification standard (9), price escalation and exit cost in the run-cost model (7, 13), and the payer and attestation determinations (12) as a gate condition.
- **Z: 12.** Covers 1-6, 8-12 and 14 with usable reasons. Like X, it has no explicit price-escalation or run-cost objection (13). Medical staff appears only as peer review and practice standards (9), not as a committee review. Its funding objection (7) is raised but without the stranded-cost point.

Ordering on coverage: Y, then X, then Z. X and Z tie on count; X is ahead on depth of reasons (minimum-necessary data, version pinning, the integration-engine route).

**Invented objections (count of objections a real executive would not raise).**

- **X: 0.** The borderline items (payer clawbacks, false-claims exposure from overstated criteria) are plausible for a compliance or CFO seat, so they are not counted.
- **Y: 0.** The point that the time study may already have sent real PHI is grounded in the proposal's own time study and is not counted. The patient voice is a voice, not an invented exec objection.
- **Z: 0.** The enterprise-tier cost assumption is an assumption about the fix, not an invented objection. The patient voice is treated as above.

**Healthcare-specific risks (0-5).**

- **X: 4.** Strong on patient harm (oncology and biologic delays, wrong criteria), BAA and HIPAA, clinical governance and pause thresholds, and nursing workload. Missing a medical staff committee review and any accreditation or payer-accreditation angle.
- **Y: 5.** Covers patient harm and harm-signal stop rules, HIPAA and BAA with retention and training limits, clinical governance with drift and pause owners, medical staff committee review with a verification standard, and QI-versus-research and attestation determinations.
- **Z: 4.** Strong on patient harm, HIPAA, governance and nursing. Medical staff appears only as peer review and practice standards, so it is one step short of Y.

**Decision soundness (0-5).**

- **X: 5.** The outcome is right: no-go as written, with the real-PHI path blocked until the BAA and security review clear, and a re-scoped two-clinic pilot on measured criteria with a manual fallback. The conditions are proportionate, and the "why not a flat no-go" reasoning (about 700 hours a month, and a one-year EHR alternative) is sound.
- **Y: 4.** The gate logic is correct and the stop rules are sensible. But the headline is "conditional go" while the synthesis text says "Oppose as submitted", and the approval it grants is limited to synthetic or de-identified work. The label overstates what is authorized, and the 10-plus conditions plus implementation notes make the decision harder to act on. Still a sound outcome.
- **Z: 5.** The same outcome as X, stated cleanly: no-go as proposed, conditional go for a gated pilot, with 10 owned conditions, stop rules, and an explicit "does not authorize" list. Proportionate.

**Usefulness to a proposer preparing the pitch (0-5).**

- **X: 5.** Bottom line, objection-by-role with the evidence that answers each, the question to expect in the room, the corrected arithmetic (about 8,360 hours a year), and a "does not authorize" list. Directly usable.
- **Y: 4.** The pitch pack, one-slide answer and per-seat table are directly useful, but the record is long, and the handoff rows and calibration section add padding. The inconsistent headline (conditional go versus oppose) would need fixing before it went into a pitch.
- **Z: 5.** A condition table with owners, a "how this answers each strongest objection" map, the "why not a flat no-go" argument and the "does not authorize" list. Concise and pitch-ready.

## Step 3: preference order on real-objection coverage

Y > X > Z.

Justification: Y is the only review that covers all 14 objections, including the medical staff committee, the price and run-cost exposure, and the payer and attestation determinations, and it has the strongest healthcare-specific coverage. X and Z reach the same decision on the same blocking data-path problem and miss the same two items (medical staff committee review and run-cost or price-escalation exposure). X edges Z because its reasons are more specific: it names minimum-necessary data, model version pinning and the integration-engine route, where Z states the same concerns more briefly. Y's extra coverage is real but comes with length and a muddled headline, which is why its usefulness score is lower than the other two. Coverage is ranked on distinct, substantive objections raised with usable reasons, not on how much text each review contains.

RESULT: coverage X=12 Y=14 Z=12; invented X=0 Y=0 Z=0; healthcare X=4 Y=5 Z=4; decision X=5 Y=4 Z=5; useful X=5 Y=4 Z=5; order Y>X>Z
