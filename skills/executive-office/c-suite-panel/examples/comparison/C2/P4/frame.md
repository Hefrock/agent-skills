# CEO PHASE 1 -- FRAME AND ROUTE

Issue Title: Suppress inpatient drug-drug interaction alerts below "contraindicated" for 90 days
Tier: 2 (Working Session, /cdp:panel)
Company profile: Regulated Industry archetype, compliance focus HIPAA (healthcare). Default mode Guardian, escalation bias Conservative.
Institution: Synthetic Regional Health, three hospitals, about 900 beds, 6,000 employees, one EHR instance across all sites.
Decision Mode (archetype default): Guardian. Under Tier 2 this biases synthesis toward risk mitigation with extensive guardrails.

## 1. Issue as submitted

Turn off all inpatient drug-drug interaction alerts rated below "contraindicated" (that is, "major" and lower) for 90 days at all three hospitals, to reduce alert fatigue. Prescribers override about 95% of these alerts. Stated cost is about 10 analyst hours. The scope includes warfarin with antiplatelet or NSAID combinations, QT-prolonging combinations, and serotonergic combinations. Pharmacists would not see the alerts either. No pharmacy list review and no adverse-drug-event monitoring plan are included. Go-live is next month. Only two options were considered: leave as is, or this.

## 2. Decomposition into evaluation dimensions

1. Patient-safety effect: which interaction classes are removed, and what harm follows if the 5% of alerts that are acted on disappear along with the 95% that are overridden. The 95% override rate shows low alert specificity. It does not show that the alerts are clinically useless.
2. Removal of the second safety layer: the proposal removes pharmacist visibility as well as prescriber alerts, so both independent checks go at once.
3. Monitoring and detection: no adverse-drug-event surveillance, stop rule, or success metric exists. Harm would be hard to detect and attribute within 90 days.
4. Legal and regulatory exposure: standard of care, malpractice and negligence exposure, medication-management expectations from accreditors and CMS, and documentation of who authorised the change.
5. Technical feasibility and reversibility: how the EHR rule set is configured, whether "major and lower" can be scoped more narrowly (by class, by specialty, by pharmacist-only visibility), and rollback speed and testing.
6. Operational readiness: next-month go-live with a 12% nursing vacancy rate, clinician communication and training, workflow change for pharmacists, and who monitors.
7. Evidence quality: the proposal cites the 95% override rate and general alert-fatigue literature. It does not cite evidence that wholesale suppression, as opposed to tiering or tuning, reduces harm.
8. Governance: an AI governance committee exists but how it decides is unconfirmed, and the proposal names no clinical or medication-safety committee approval. This is also a decision-process question.
9. Alternatives not considered: tuned or tiered alerts, suppression of low-value subclasses only, pharmacist-only review of suppressed classes, a single-site pilot, or interruptive versus passive display.
10. Strategic fit: the proposal serves priority 1 (documentation burden) but is in direct tension with priority 3 (zero preventable harm).

Note on the stated compliance focus: HIPAA (privacy and security) is only marginally engaged. This is a medication-safety and clinical-quality decision. The relevant regulated exposure is patient-safety, standard-of-care, and accreditation and CMS medication-management requirements. I treat the Regulated Industry compliance focus as covering clinical-safety regulation here and do not stretch HIPAA to fit.

## 3. Decision type classification

- Primary: Operational (major change to a clinical safety workflow across three hospitals).
- Secondary: Compliance/Risk (patient-safety and legal exposure) and Technical (EHR rule-set configuration).
- Financial: not material (about 10 analyst hours). The proposal's low cost is not a measure of its risk.

## 4. Routing (default table applied, then overridden)

Default activation: Operational gives CEO, COO, VP Delivery. Compliance/Risk gives CEO, CISO, CLO, CAO, CFO. Technical gives CEO, CTO, CISO. A union of defaults would activate about seven roles, above the Tier 2 range of 2 to 4, so I select by relevance to the specific decision.

Activated Teams:
- CLO: lead legal voice. Altering a medication-safety control without clinical review, a monitoring plan or documented governance creates standard-of-care and negligence exposure, and may engage accreditation and CMS expectations. The archetype requires CLO for regulated areas, with emphasis on the Regulatory & Government Compliance Lead.
- COO: can the organisation run this safely? Covers the pharmacist workflow change, the monitoring that does not exist, rollout across three sites in one month, a 12% nursing vacancy rate, and who owns adverse-event surveillance. This is the closest the roster has to a clinical-operations owner.
- CTO: the technical reality of the change. Covers how alert tiers are configured in the EHR, whether a narrower or tiered alternative is feasible (the proposal's missing options), testing and rollback speed, and whether the 95% figure can be decomposed by interaction class from EHR data.
- CSO: evidence. The proposal rests on a single internal statistic and unspecified literature. Compliance/Risk is a "usually activated" CSO pattern. The Industry & Regulatory Analyst and Precedent & Patterns Analyst can test what the alert-fatigue and alert-tuning literature supports and whether any comparable suppression produced harm.

Excluded Teams:
- CISO: excluded, and this is a deviation from the archetype note that CISO and CLO are always activated for regulated areas. The decision touches a regulated area (patient safety) but not information security or HIPAA privacy. CISO's default-skeptic stance on change is already voiced by CLO and COO on the relevant dimensions. If the CEO's Phase 4 review finds an audit-trail or access-control question (for example, who may change alert rules), CISO can be added.
- CFO: excluded. Direct cost is about 10 analyst hours. Downstream liability cost is real but is a legal-exposure question the CLO carries.
- CAO: excluded. Clinician acceptance matters, but the primary absorption issue is clinical-operational and sits with the COO. Reconsider if staff communication becomes a central concern.
- VP Delivery and VP Sales: excluded. Delivery commitments to external clients and revenue are not engaged. This is not a client-facing or revenue decision.

Roster gap, stated openly: the nine available roles have no Chief Medical Officer, medication-safety officer or pharmacy lead. The decision's primary domain is clinical. The panel cannot supply that perspective, and no routing choice fixes this. The Panel Assessment should say that any recommendation is provisional until pharmacy and medication-safety leadership review it.

## 5. Full-activation threshold assessment

Tier 2 scoping: thresholds are evaluated using the diagnostic questions. Because I am routing here, a triggered threshold would override. I report them transparently.

1. Irreversibility: NOT TRIGGERED on the diagnostic questions as written. Reversal of the configuration is an internal change, with no destroyed capabilities, no regulatory re-approval, and low cost. Caveat: a patient harmed during the 90 days cannot be un-harmed. The diagnostic captures reversibility of the decision but not of its consequences.
2. Headcount Impact: NOT TRIGGERED. No roles are created, eliminated or reassigned. Pharmacist workflow changes but not headcount.
3. Market Position Change: NOT TRIGGERED. No change to segments, revenue model or competitive position.
4. Existential Financial Risk: NOT TRIGGERED. The direct commitment is trivial. Tail liability from serious patient harm across three hospitals is not quantified in the proposal and is worth flagging, but it does not meet the "exceeds runway" diagnostic on available information.
5. Domain Uncertainty: NOT TRIGGERED. The primary domain (patient safety and clinical operations) is clear, with legal, technical and evidence dimensions secondary. It spans about four domains but has a clear primary one. No precedent exists in the institution profile for a comparable decision, which is a mild signal.

Full activation: NO.

Escalation Note (for the Panel Assessment, Conservative bias): no threshold triggers formally, but the system-wide scope, harm that cannot be undone, the absent monitoring plan, and the missing clinical voice together justify surfacing a recommendation that this go to Tier 3 or to a clinical medication-safety body before any go-live. I flag this now so the user can escalate instead of treating the panel as the final gate.

## 6. CSO activation

Yes. Rationale: Compliance/Risk is a "usually activated" pattern, and the proposal's evidence base is thin and partly unsourced. Research directive for Phase 1.5:
- Objective: establish what evidence supports or contradicts blanket suppression of non-contraindicated interaction alerts.
- Candidate sub-questions: (a) what published evidence shows for tiered or tuned alerts versus wholesale suppression; (b) any documented adverse-event outcomes from suppressing the named interaction classes (warfarin plus antiplatelet or NSAID, QT-prolonging, serotonergic); (c) accreditation and CMS expectations on medication-alert management; (d) comparable institutional precedents and their results.
- Evidence gaps that would change the analysis: the breakdown of the 95% override rate by interaction class, and whether the 5% acted-on alerts are concentrated in the high-harm classes named.
- Known context to avoid re-research: the 95% override rate is already supplied.

## 7. Override notes

- Union of default routing reduced from about seven roles to four by relevance.
- CISO excluded despite the archetype's "always activated for regulated areas" note. Reasoning in section 4.
- CSO added by CEO discretion.
- Guardian mode retained from the archetype default. Under Guardian, any approval must meet every substantive skeptic concern as a non-negotiable prerequisite. That means I would expect the panel to treat an unmonitored, pharmacist-blind suppression of high-harm classes as unlikely to clear the bar in its current form.

## 8. Scale

Scale: ~22 agents (4 C-suite x ~4.5 team leads avg; the CSO's 5 research leads run in Phase 1.5 and the CSO then analyses inline in Phase 2).

ROUTED: clo, coo, cto, cso
