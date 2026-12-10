# CEO Phase 1: Frame and Route

Issue: Virtual nursing program for fall-risk patients (P1)
Tier: 2 (Working Session, /cdp:panel)
Company archetype: Regulated Industry (healthcare, HIPAA compliance focus)
Default decision mode for this archetype: Guardian (escalation bias: Conservative)
Company context: Synthetic Regional Health, a three-hospital system with about 900 beds, 6,000 employees and 40 clinics. Priorities: less documentation burden, primary care access, zero preventable harm, 2% operating margin by FY2028. FY2027 capital is already allocated. Open nursing vacancy rate is about 12%. An AI governance committee exists, but how it decides is unconfirmed.

## Step 1: Decomposition into evaluation dimensions

1. Clinical safety and outcomes. Would remote camera monitoring reduce injurious falls, and what is the evidence? The 40% reduction comes from a vendor case study elsewhere, against a local baseline of 41 injury falls on three units. Does remote watching replace or erode the presence of bedside staff?
2. Workforce and operational feasibility. The program pulls 8 FTE of experienced nurses off the floor while the system carries a 12% nursing vacancy rate. Backfill, unit staffing, nurse-call integration, escalation response time and workflow handoffs all matter.
3. Patient privacy, consent and information security. In-room cameras and two-way audio generate PHI-adjacent video and audio in patient rooms. Vendor-managed cloud hosting raises BAA, access control, retention, recording and breach questions.
4. Legal and labor exposure. Open items are the union position on video monitoring, patient consent and notice, state surveillance and recording law, nurse licensure and standard-of-care questions for remote assessment, and liability allocation with the vendor.
5. Financial structure. About $1.1M for the 6-month pilot and about $1.6M a year afterward, funded from operating budget because capital is allocated. The questions are recurring run-rate against the 2% margin target, backfill and recruitment cost, and the vendor contract's exit terms.
6. Governance and evidence. Which body approves a patient-facing AI/monitoring technology (the AI governance committee's decision rule is unconfirmed), and what pilot success criteria and stop rules exist. The proposal lists three unknowns (patient acceptance, union position, nurse-call integration) that gate the go/no-go.
7. Option comparison. The proposal considers only do-nothing, more sitters, or this program. It offers no cost or outcome comparison for the sitter option and no scoped or staged variant.

## Step 2: Decision type classification

- Primary: Operational (workflow restructuring: remote nursing role, new care model on three units).
- Secondary: Compliance/Risk (patient privacy, HIPAA, labor relations, clinical liability).
- Secondary: Technical (vendor cloud platform, camera carts, nurse-call integration).
- Secondary: Financial (unbudgeted operating spend with recurring run-rate).

## Step 3: Routing against the default activation table

Default sets: Operational = CEO, COO, VP Delivery. Compliance/Risk = CEO, CISO, CLO, CAO, CFO. Technical = CEO, CTO, CISO. Financial = CEO, CFO, COO.

The Tier 2 cap is 4 roles, so I selected on what is most determinative for this specific decision rather than taking a union of defaults.

Activated Teams:
- COO: Primary domain. The proposal is at heart a workforce and care-delivery redesign: 8 FTE off the floor during a 12% vacancy rate, nurse-call integration, escalation workflow, and whether virtual nurses actually reduce falls or just relocate risk. The COO also owns the vendor/procurement lens.
- CISO: The Regulated Industry archetype always activates CISO for decisions touching regulated areas. Patient-room video and audio, a vendor-managed cloud service and a new network-connected device fleet are a direct HIPAA security and privacy surface (identity and access, recording retention, vendor risk).
- CLO: Always activated under the archetype for regulated areas. Emphasis is the Regulatory and Government Compliance Lead (HIPAA, state recording and consent law), plus Employment and Labor (union position on video monitoring), Contracts (BAA, liability, termination terms) and IP and Data Privacy.
- CFO: The $1.1M pilot and $1.6M/yr run-rate land in operating budget, not allocated capital, against a 2% margin target. The CFO's mandate to find the costs not in the proposal fits: backfill for 8 experienced nurses, vendor escalators, integration work, and the post-pilot commitment.

Excluded Teams:
- CAO: Workforce absorption and union relations are real, but the labor-law side is covered by the CLO's Employment and Labor lead and the staffing side by the COO. Adding CAO would exceed the Tier 2 cap. If the union position proves adverse, escalate to add CAO.
- CTO: Integration with nurse call and the EHR matters, but the technical risk that determines the decision is security and privacy (CISO) and workflow fit (COO), not architecture opportunity. The integration unknown is covered by the COO's operations and CISO's security architecture leads.
- VP Delivery: Default for Operational, but its client-commitment and delivery-standards lens maps weakly onto a hospital care-delivery setting. The COO's process and quality lead covers it.
- VP Sales: No revenue, market or sales dimension.
- CSO: Not activated. The 40% vendor claim is an evidence weakness, but at Tier 2 a research cascade (Phase 1.5) would consume a slot and sequence ahead of the domain work. I am routing the evidence gap to the COO and CFO as an explicit question (is there independent, peer-reviewed or comparable-site evidence, and what does local baseline imply?) and flagging that the panel should recommend CSO research if the verdict hinges on it.

## Step 4: Full-activation threshold assessment

Per the Tier 2 scoping rule, I evaluate all five conditions but do not override my role selection. Any triggered condition is reported as an escalation recommendation.

1. Irreversibility: NOT TRIGGERED. It is a 6-month pilot with a defined end. Reversal needs no regulatory re-approval, and the cost of stopping is below 50% of the program cost. A caveat is that redeploying 8 experienced nurses off the floor and back is a soft capability cost, and a post-pilot $1.6M/yr commitment could harden into an entrenched cost if the vendor contract has lock-in terms.
2. Headcount Impact: NOT TRIGGERED. 8 FTE is about 0.13% of 6,000 employees, and even counting all nurses on three units the affected share is far below 30%. No role categories are eliminated, though a new role category (virtual nurse) is created.
3. Market Position Change: NOT TRIGGERED. Same patient segments, same revenue model, no competitive repositioning.
4. Existential Financial Risk: NOT TRIGGERED. $1.1M is small relative to a 900-bed system, with no single-source dependency that threatens continuity and no leverage change. The risk is margin drag (a $1.6M/yr recurring cost against a 2% margin goal), not survival.
5. Domain Uncertainty: NOT TRIGGERED, with a flag. The decision spans 4+ domains (ops, security, legal, finance, clinical quality), but there is a clear primary domain (operational workforce and care-delivery change) with well-understood secondary effects. Whether the institution has run a comparable patient-monitoring or AI technology decision before is not stated in the profile, and the AI governance committee's authority is unconfirmed. I treat that as a governance gap for the panel to surface, not a routing ambiguity.

Full activation: NO.

Escalation note: with a Conservative escalation bias, I recommend the panel treat these as tripwires for escalating to Tier 3 with full activation: (a) the union formally opposes or the labor agreement requires bargaining over video monitoring; (b) the vendor contract has multi-year lock-in or the recording and retention terms cannot meet HIPAA requirements; (c) the AI governance committee asserts jurisdiction and requires a formal review the pilot timeline cannot meet.

## Step 5: CSO activation, overrides and mode

- CSO Activation: No (see exclusion above). Evidence gap on the vendor claim is passed to COO and CFO.
- Override Notes: Departed from the default tables by (i) dropping VP Delivery and CAO and CTO from their default sets to stay within the Tier 2 cap, (ii) adding CLO and CISO because the Regulated Industry archetype requires them for regulated-area decisions, and (iii) adding CFO from the Financial/Compliance defaults for the operating-budget and run-rate questions.
- Decision Mode: Guardian (archetype default). Skeptic concerns are treated as prerequisites rather than optional recommendations, which fits a patient-room surveillance technology in a regulated setting. The panel should tell the user that an Analyst or Sentinel pass would be a useful comparison given thin evidence and a recoverable-downside question.

## Questions framed for the activated roles

- COO: Can the 3 units run safely with 8 experienced nurses removed from bedside roles at a 12% vacancy rate, and what is the backfill plan? What are the escalation response time and nurse-call integration requirements? How does the program compare operationally with more sitters?
- CISO: What is the data flow for in-room video and audio, who can see or record it, where is it stored, and does the vendor's cloud meet HIPAA security rule safeguards? What is the vendor risk posture (BAA, SOC 2, breach notification)?
- CLO: What patient consent and notice is required, does state law restrict room recording or audio capture, what is the union's contractual position, and how are liability and standard-of-care for remote assessment allocated with the vendor?
- CFO: What are the all-in costs including backfill, integration, vendor escalators and exit terms? How does a $1.6M/yr run-rate affect the 2% margin target, and what source in operating budget absorbs the pilot given capital is allocated? What evidence threshold justifies the spend?

Scale: ~16 agents (4 C-suite x ~3 team leads avg)

ROUTED: coo, ciso, clo, cfo
