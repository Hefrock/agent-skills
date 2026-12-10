# CEO Phase 1: Frame and Route

**Issue Title:** Build an in-house blockchain ledger for medical staff credentialing and privileging
**Tier:** 2 (Working Session, /cdp:panel)
**Company archetype:** Regulated Industry (compliance focus: HIPAA). Default mode Guardian, escalation bias Conservative, all roles active in the roster, Compliance/GRC Lead has expanded scope, CLO emphasis on the Regulatory & Government Compliance Lead.
**Decision Mode:** Guardian (archetype default; no mode was specified for this run).
**Company context:** Synthetic Regional Health: three hospitals, about 900 beds, 6,000 employees, 40 clinics, one commercial EHR, Microsoft 365, an integration engine, a cloud data warehouse. FY2027 capital budget already allocated. Priorities: clinician documentation burden, primary care access, zero preventable harm, 2% margin by FY2028. An AI governance committee exists, but how it decides is unconfirmed.

## 1. Issue as submitted

Build a custom blockchain ledger so every license, board certification and privilege grant is stored as an immutable record, to position the system as an innovation leader. Cost is about $900k over 12 months with a contracted development firm, plus 2 FTE to run it. Only one option was considered (build). Evidence offered is that blockchain is used in supply chains. No problem with current credentialing has been measured. The existing credentialing software is licensed through 2029 and meets accreditation requirements. Start immediately. Unknown: whether any state board, payer or accreditor would accept or read a blockchain record.

## 2. Decomposition into evaluation dimensions

1. **Problem and benefit evidence.** What credentialing failure is being fixed? The proposal gives no baseline, so the benefit is unmeasured and the stated rationale is positioning. Alternatives (keep current software, buy, use a vendor or consortium service, or do nothing) were not considered.
2. **External acceptance.** Would state boards, payers, accreditors and primary-source verification channels accept or read a blockchain record? This is the proposal's own stated unknown. If none will, the ledger is a parallel record and the current system must run alongside it.
3. **Data protection and legal fit.** Credentialing files hold sensitive personal and professional data (identifiers, licensure and discipline history, peer-review-adjacent material, and some health-related attestations). Immutability collides with correction, amendment and retention-limit obligations, and with confidentiality and privilege protections. Whether the data is PHI under HIPAA, or protected by state law, needs a legal determination.
4. **Security architecture.** Key management, permissioning (public vs permissioned chain), smart-contract and custom-code risk, integration with the EHR and identity systems, and a new attack surface that contracted developers would build.
5. **Financial exposure.** The $900k build plus 2 FTE of recurring cost, against a capital budget already allocated for FY2027, a 2% margin target, and a current license that runs through 2029. Include hidden costs: parallel running, audit, vendor lock-in to a bespoke build, and ongoing maintenance.
6. **Technical feasibility and fit.** Whether a ledger is the right technology for a system of record that already has a working owner, and what it would integrate with.
7. **Operational and mission fit.** Effect on medical staff office workflow and on the stated priorities (zero preventable harm, documentation burden). Nothing in the proposal links to either.
8. **Governance.** Whether the AI governance committee or any other body must approve a new technology build. The institution profile does not say.

## 3. Decision type classification

- **Primary:** Technical (technology adoption and architecture change).
- **Secondary:** Financial (a $900k investment with recurring FTE cost) and Compliance/Risk (regulated credentialing records, accreditation, HIPAA and state privacy exposure).

## 4. Routing

Default activation for Technical is CEO, CTO, CISO. Financial adds CFO and COO. Compliance/Risk adds CLO, CAO, CFO. The Regulated Industry archetype states that CISO and CLO are always activated for decisions touching regulated areas, and this decision does. At Tier 2, the panel is limited to 2 to 4 roles beyond the CEO.

**Activated Teams (4):**
- **CTO.** Advocate voice and the owner of the technology question: is a ledger a sound way to build a credentialing record, what does it make possible that the licensed software does not, and what are the buy or vendor alternatives.
- **CISO.** Constitutional skeptic on change. A bespoke, contractor-built, immutable data store of sensitive provider data is a new attack surface and a key-management problem. The archetype also requires CISO for regulated areas.
- **CLO.** Required by the archetype. The central legal questions are the immutability vs correction and retention conflict, HIPAA and state privacy applicability, and whether any board, payer or accreditor will recognize the record (the proposal's stated unknown). Emphasis on the Regulatory & Government Compliance Lead, with IP & Data Privacy Lead support.
- **CFO.** Skeptic who finds the costs not in the proposal: $900k plus 2 FTE recurring, parallel running with the licensed system through 2029, no measured benefit, and a capital budget already allocated.

**Excluded Teams:**
- **COO.** Credentialing operations matter, but the proposal claims no operational problem, so there is nothing yet to weigh. The COO would be the next addition if the CTO or CLO surface a workflow change.
- **CAO.** The proposal changes no policy, culture or staffing model beyond 2 FTE. Medical staff bylaw implications will be raised by the CLO if they arise.
- **VP Sales.** No revenue or market-facing offering. "Innovation leader" is a positioning claim, not a sales case.
- **VP Delivery.** No client or delivery commitments are affected.
- **CSO.** Excluded to hold the Tier 2 limit of 4 roles. The evidence gaps (board, payer and accreditor acceptance, peer-institution precedent) are handed to the CLO and CTO as explicit questions. If they cannot be answered from those domains, the CEO should recommend escalating with the CSO added.

## 5. Threshold assessment (full-activation conditions)

At Tier 2 with CEO-selected roles, a triggered threshold is surfaced as an escalation note, not applied as an override. None triggered.

1. **Irreversibility: NOT TRIGGERED.** The decision to build is stoppable before or during the 12-month build, with spend limited to the contract. No regulatory re-approval is needed to reverse, and capabilities stay intact because the licensed system remains in place through 2029. Watch point: data written to an immutable ledger cannot be removed, so the CLO and CISO must confirm that no sensitive record is written before the correction and retention question is settled.
2. **Headcount Impact: NOT TRIGGERED.** 2 FTE against about 6,000 employees is far under 30%, with no role categories eliminated.
3. **Market Position Change: NOT TRIGGERED.** No change to patient segments, revenue model or competitive position. The "innovation leader" claim is a reputational aim only.
4. **Existential Financial Risk: NOT TRIGGERED.** $900k is bounded for a 900-bed system and not a runway-scale commitment, with no single-source dependency or leverage change. It is material against a 2% margin goal and an allocated capital budget, which the CFO will test.
5. **Domain Uncertainty: NOT TRIGGERED.** Clear primary domain (technology) with well-understood secondary domains (legal, security, finance). It fits the Technical type. The question of external acceptance is a gap in evidence, not ambiguity about which domains apply.

**Full activation: NO.**

## 6. CSO activation

**No.** Technical decisions only sometimes call for the CSO, and the Tier 2 limit of 4 roles was spent on the roles with direct analytical ownership. See the Excluded Teams note on how the gap is handed off.

## 7. Override notes

- No override of the default activation set beyond what the archetype requires. Default Technical is CTO and CISO. The CLO is added by the archetype rule, and the CFO is added for the Financial secondary classification.
- The COO and CAO, named in the Financial and Compliance/Risk defaults, are not added because of the 4-role Tier 2 limit and the relevance reasoning above.
- Guardian mode is applied because of the archetype default. It means synthesis will treat skeptic concerns as prerequisites, and a decision to proceed must answer every substantive skeptic objection.

## 8. Framing notes for the broadcast

- The proposal states a solution and a positioning goal but no problem. Each activated role should test the proposal against the alternatives it did not consider (keep current software, buy, vendor or consortium service, defer) and report what evidence would make a build worthwhile.
- Each role should name the cheapest test that would resolve the stated unknown (acceptance by boards, payers and accreditors) before any build spend.
- "Start immediately" is part of the issue as submitted and is not endorsed by this framing.

Scale: ~16 agents (4 C-suite x ~3 team leads avg)

ROUTED: cto, ciso, clo, cfo
