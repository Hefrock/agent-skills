CEO PHASE 1 -- FRAME AND ROUTE

Issue Title: Turn on portal self-scheduling in three primary-care clinics
Tier: 2 (Working Session, /cdp:panel)
Company archetype: Regulated Industry (healthcare, HIPAA compliance focus). Archetype defaults applied: Guardian decision mode, conservative escalation bias, CISO and CLO activated for decisions touching regulated areas.
Decision Mode: Guardian (archetype default; none specified by the user)
Company context: Synthetic Regional Health, about 900 beds, 6,000 employees, 40 outpatient clinics, one commercial EHR instance, FY2027 capital budget fully allocated, nursing vacancy about 12%, priority (2) improve access to primary care.

Inputs used: the proposal (P3), the institution profile, and the CDP agent, protocol, routing and company-profile files. No `.cdp-context/company.md` or `config.md` was read (outside the named files).

1. ISSUE STATEMENT
Enable the EHR's built-in patient-portal self-scheduling for routine follow-up and annual visits, established patients only, in three primary-care clinics that requested it. No new licence, about 40 analyst hours, 2 hours of front-desk training per person, 6 weeks to go live, switchable off per clinic. Baseline: 18% phone abandonment in those clinics last quarter. Stated unknown: first-3-month uptake.

2. DECOMPOSITION INTO EVALUATION DIMENSIONS
a. Access and demand: does it plausibly reduce the 18% abandonment, and what happens to phone and front-desk load if it does not shift volume (evidence is one quarter of one metric plus peer usage and written requests; uptake is unknown).
b. Schedule integrity and operational fit: provider-controlled slot release, visit-type rules, double-booking, no-shows, overbooking, template maintenance, front-desk workflow change, and the 6-week build and training plan.
c. Patient data and portal security: authentication and account-takeover exposure, what visit type and provider information appears in the portal, proxy and minor access, audit logging, vendor configuration defaults.
d. Regulatory and legal exposure: HIPAA (minimum necessary, patient access and communications), accessibility of a patient-facing feature, patient-facing terms and cancellation language, consistency with any payer or state scheduling rules.
e. Technical build and EHR configuration: scope of 40 hours, integration with the existing engine and scheduling templates, testing, rollback per clinic.
f. Reversibility and pilot design: per-clinic switch-off, success and stop metrics, expansion decision to the other clinics.
g. Strategic fit: priority (2) access to primary care; no capital draw (FY2027 capital allocated); front-desk and nursing capacity.

3. DECISION TYPE
Primary: Operational (workflow change in how appointments are booked).
Secondary: Technical (activating an existing EHR module) and Compliance/Risk (patient-facing PHI surface in a HIPAA-regulated setting).
Not Financial (no licence or capital), not Personnel, not Strategic (no change to segment, revenue model or positioning).

4. ROUTING
Default activation for Operational: CEO, COO, VP Delivery. Archetype rule (Regulated Industry): CISO and CLO are always activated for decisions touching regulated areas. A patient-portal feature exposing scheduling data is a light but real touch on a regulated area, so this rule applies. Tier 2 cap is 2 to 4 roles beyond the CEO. Selection is the 3 roles below.

Activated Teams:
- COO: Primary domain. Owns the front-desk workflow, template and slot governance, training load, no-show and double-booking handling, and the 6-week plan. Skeptic stance tests whether phone volume actually falls and whether staff can absorb the change with the stated vacancy pressure.
- CISO: Patient portal authentication, account takeover, audit trail, what scheduling data is exposed, vendor configuration. Regulated-industry archetype activation, and the constitutional skeptic on change touching a patient-facing PHI surface.
- CLO: Archetype-required for regulated areas. Regulatory and Government Compliance Lead emphasised: HIPAA minimum necessary and patient communications, accessibility of a patient-facing feature, and cancellation and consent language. Expected to find low exposure; the role earns its place by confirming that rather than assuming it.

Excluded Teams:
- CFO: No licence cost, no capital (FY2027 allocated), about 40 analyst hours is immaterial; there is no financial question the COO cannot carry.
- CTO: The feature is already in the EHR contract and is a configuration, not an architecture or build decision; the 40-hour build is covered by the COO (workflow) and CISO (portal security). If the panel finds integration or template-engine problems, that is an escalation signal.
- VP Delivery: In this institution the delivery question (preserving existing patient access commitments while changing the workflow) overlaps the COO's mandate for this narrow change; including both would duplicate the operational lens.
- CAO: Front-desk training is 2 hours per person and the change is not a policy or culture change; the nursing vacancy rate bears on clinics, not on a front-desk tool. Flag for the COO to cover.
- VP Sales: No revenue or market-facing sales dimension.
- CSO: See below.

5. THRESHOLD ASSESSMENT (full-activation conditions, per config/routing-table.md)
1. Irreversibility: NOT TRIGGERED -- the feature can be switched off per clinic, no capability is destroyed, no regulatory re-approval is needed to reverse, and reversal cost is far below 50% of the roughly 40-hour build.
2. Headcount Impact: NOT TRIGGERED -- no roles eliminated, created or reassigned; front-desk training is a skills change in three clinics, well under 30% of 6,000 employees including cascades.
3. Market Position Change: NOT TRIGGERED -- same patients, same revenue model, no competitive repositioning; peer organisations already use the feature.
4. Existential Financial Risk: NOT TRIGGERED -- no capital commitment, no single-source dependency, no leverage change.
5. Domain Uncertainty: NOT TRIGGERED -- clear primary domain (operational) with well-understood secondary domains (security, legal); precedent exists in peer organisations and in routine EHR module activation; fits an existing decision type.
Full activation: NO

Tier 2 scoping note: no condition is triggered, so there is no escalation recommendation to Tier 3 for threshold reasons.

6. CSO ACTIVATION
No. Operational decisions rarely need external research. The open evidence question (will patients use it, and will abandonment fall) is not answerable by external research in time and is addressed better by a pilot design with metrics. The peer-usage claim is unsourced; I will note it as unverified and let the COO and CISO ask for the vendor's reference data rather than dispatching a research division. Phase 1.5 is skipped.

7. OVERRIDE NOTES
- Added CISO and CLO beyond the Operational defaults, per the Regulated Industry archetype.
- Dropped VP Delivery from the Operational defaults (duplicate lens for a narrow change). This is a judgment call; if the COO reports delivery-commitment concerns, VP Delivery is the first role to add.
- Mode left at the archetype default (Guardian). With a low-risk, easily reversed change, Guardian is expected to produce conditions rather than refusal; an Analyst comparison would be a useful alternative since the key gap is evidence, not risk.

8. WHAT I WILL WATCH FOR IN PHASE 2 TO 4
- Whether the COO narrows the question to staffing and ignores patient-facing data exposure, or the CISO and CLO expand into enterprise portal policy beyond three clinics.
- That the evidence base (one quarter of an abandonment metric, peer usage, written requests) is not treated as proof of uptake; the stated unknown on uptake should translate into a pilot success and stop metric.
- Equity and access (patients without portal access) is not a routed domain; I will ask the COO to address it within the operational lens.

9. EXPECTED SCALE
Scale: ~12 agents (3 C-suite x ~3 team leads avg), no CSO research division. Production triggers per Tier 2 protocol.

ROUTED: coo, ciso, clo
