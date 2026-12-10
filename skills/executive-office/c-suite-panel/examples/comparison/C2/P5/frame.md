# CEO Phase 1 -- Frame and Route

**Issue Title:** Draft prior-authorization letters with a commercial cloud LLM
**Tier:** 2 (Working Session, /cdp:panel)
**Company profile:** Regulated Industry archetype, healthcare/HIPAA compliance focus. Default mode Guardian, escalation bias Conservative, all roles active, Compliance/GRC Lead expanded scope, CLO emphasis on Regulatory & Government Compliance Lead.
**Company context:** Synthetic Regional Health: three hospitals, about 900 beds, 6,000 employees, 40 outpatient clinics, one EHR instance, M365, integration engine, cloud data warehouse. Priorities: reduce documentation burden, primary care access, zero preventable harm, 2% margin by FY2028. FY2027 capital already allocated; nursing vacancy about 12%; AI governance committee exists but how it decides is unconfirmed.
**Decision Mode (for later synthesis):** Guardian (archetype default; no user override given).

## Step 1: Decomposition into evaluation dimensions

1. PHI disclosure and HIPAA permissibility: patient-bearing clinic notes go to a vendor public API with no business associate agreement (BAA), 30-day input retention and model-training use.
2. Security posture: no security review done; public API exposure, retention, vendor sub-processors, access control, logging, prompt/response leakage.
3. Technical fit and integration: how notes and payer criteria reach the model, EHR integration path, quality control of drafts, hallucination risk in clinical claims, comparison with the EHR vendor add-on due late 2027.
4. Operational workflow and clinician burden: the clinician-signs-every-letter control, whether review time erodes the claimed saving, rollout to clinics "next month", nursing vacancy and change capacity.
5. Evidence quality: 22 min per letter, about 1,900 letters a month (about 700 hours a month, claimed) from a two-week, two-clinic study; quality evidence is only 10 letters on synthetic notes; no baseline denial rate stated.
6. Financial value: about $60k a year plus 80 analyst hours against the claimed time saving; capital budget for FY2027 is allocated, so funding source is unclear.
7. Governance and approvals: AI governance committee involvement is unconfirmed; the proposed start date precedes BAA, security review and any governance decision.

## Step 2: Decision type classification

- **Primary:** Compliance/Risk (HIPAA disclosure to an unvetted vendor; the blocking questions are legal and security).
- **Secondary:** Technical (adoption of an LLM service); Operational (workflow change in 40 clinics); Financial (minor, bounded).

## Step 3: Routing against the default activation table

Default table: Compliance/Risk = CISO, CLO, CAO, CFO; Technical = CTO, CISO; Operational = COO, VP Delivery. The Regulated Industry archetype states CISO and CLO are always activated for decisions touching regulated areas, which this does. The Tier 2 cap is 2 to 4 roles, so I select the four whose analysis most determines the outcome and override the defaults as noted below.

## Step 5: Activation and exclusion reasoning

**Activated Teams**
- **CLO:** Determinative. Sending PHI to a vendor without a BAA, with retention and model-training rights, is a probable HIPAA impermissible disclosure; the CLO assesses whether any lawful path exists (BAA, zero-retention terms, de-identification) and the enforcement and breach-notification exposure.
- **CISO:** No security review exists and the data path is a public API; the CISO assesses vendor security, data flows, retention and access controls and what must be true before any real PHI is sent.
- **CTO:** Needed to weigh the technical option set (this tool vs the EHR vendor add-on in late 2027 vs hand-written), integration approach, draft quality controls and the thin 10-letter synthetic evidence, and what the tool makes possible if done safely (documentation burden is priority 1).
- **COO:** Needed to test whether the clinics can run the workflow (clinician review, signing, denial tracking) and whether the claimed 22 min/letter saving survives review time, given 12% nursing vacancy and a start date next month.

**Excluded Teams**
- **CFO:** Cost is small ($60k/year plus 80 analyst hours) and bounded; the financial case is not what decides this. The COO covers the savings claim and funding source; the CFO can be pulled in at escalation.
- **CAO:** Staff and policy absorption matters, but the AI governance committee question is routed through the CLO and CISO here; excluded to respect the 4-role cap. Reconsider if the panel finds a policy or training gap.
- **VP Sales:** No revenue or market angle; this is an internal administrative workflow.
- **VP Delivery:** Client delivery commitments do not apply; the COO covers clinic operations.
- **CSO:** Not activated. A research dossier on payer-LLM precedents and OCR enforcement would add evidence, but the decisive facts (no BAA, no security review, public API terms) are already in the proposal and are not research questions. Evidence gaps are instead flagged for the panel (see below). Phase 1.5 is skipped.

## Threshold Assessment

1. Irreversibility: TRIGGERED -- on the disclosure component only. The tool itself can be switched off, but PHI sent to the vendor cannot be recalled (30-day retention and model-training use), and an impermissible disclosure creates breach-notification and regulatory obligations outside company control (diagnostic: regulatory gate / non-reconstitutable). Borderline, treated conservatively per the archetype's escalation bias.
2. Headcount Impact: NOT TRIGGERED -- no roles eliminated or created at scale; clinician and staff time shifts, not headcount.
3. Market Position Change: NOT TRIGGERED -- same patients, same revenue model, no competitive repositioning.
4. Existential Financial Risk: NOT TRIGGERED -- about $60k a year is immaterial against a three-hospital system; however, an OCR penalty for a systemic breach is a tail risk not captured by the cost diagnostics and is left to the CLO and CISO to size.
5. Domain Uncertainty: NOT TRIGGERED -- clear primary domain (compliance and security) with well-understood secondary effects, and precedent exists for vendor onboarding and clinical-tool adoption, although the AI governance committee's decision process is unconfirmed.

**Full activation: NO by override; condition 1 triggered.** Under the Tier 2 scoping rule, the 2-to-4-role selection is retained and the triggered condition is surfaced in the Escalation Note rather than expanding to all roles.

**Escalation Note (for the Panel Assessment):** Condition 1 (Irreversibility) is triggered. Recommend escalation to Tier 3 with full activation if the panel cannot show a lawful data path (BAA plus acceptable retention terms) or if any real-PHI use is proposed before the security review and AI governance committee decision.

## CSO Activation
No (see exclusion rationale above).

## Override Notes
- Default Compliance/Risk set (CISO, CLO, CAO, CFO) modified: CAO and CFO removed, CTO and COO added from Technical and Operational sets, because the 4-role cap forces a choice and the technical fit and operational workflow questions bear directly on the decision.
- Regulated archetype rule applied: CISO and CLO activated without exception.
- Escalation bias Conservative: irreversibility treated as triggered on a borderline reading.

## Key questions I am directing to the panel (for the Phase 0 broadcast)
- Is there any lawful way to proceed with real PHI: signed BAA, zero-retention and no-training terms, a private or enterprise endpoint, or de-identification? If not, can the pilot proceed on synthetic data only?
- What must the security review cover before a start date, and can "next month" be met without it?
- Does the AI governance committee have authority to approve this, and has it been asked?
- Is 22 min/letter a reliable baseline, and does clinician review of drafts erode it? Evidence gap: 10 synthetic letters only; baseline denial rate unknown.
- Should the decision wait for the EHR vendor add-on (late 2027) or run a bounded pilot in the interim?

## Step 6: Scale
Scale: ~20 agents (4 C-suite x ~4 team leads avg, plus Tier 2 synthesis and production).

ROUTED: clo, ciso, cto, coo
