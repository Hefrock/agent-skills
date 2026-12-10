PANEL ASSESSMENT: Turn on portal self-scheduling in three primary-care clinics
Assessment ID: PA-20261209-001
Date: 2026-12-09
Decision Type: Operational (secondary: Technical, Compliance/Risk)
Tier: 2 (Working Session)
Decision Mode: Guardian (Regulated Industry archetype default; none specified by the user)

Eval reduction: production, logging and file-index steps skipped. Synthesis methodology: all three executive summaries show Approve with Conditions at Medium confidence, so no conflicting positions were detected and, per Step 1, no conflict-triggered deep-dive was needed. Because the summaries alone do not carry the conditions a Guardian decision must convert into prerequisites, I read the conditions sections of all three recommendations as well. Deep-dive trigger: None -- no conflicts detected.


ISSUE SUMMARY

Three primary-care clinics have asked to enable the EHR's built-in portal self-scheduling for routine follow-up and annual visits for established patients. The proposal costs no licence or capital, about 40 analyst hours and 2 hours of training per front-desk staff member, and can go live in 6 weeks with a per-clinic off switch. It answers an 18% phone abandonment rate and strategic priority (2), access to primary care. The key tension is that the change looks small and reversible, but it puts a write capability and PHI-bearing display on an internet-facing patient surface. It also adds a second booking channel to understaffed front desks, and its only benefit driver (uptake) is unknown. Its claims of no cost, an easy switch-off and peer success are all unverified.


ACTIVATED DOMAINS

| Domain | Rationale |
|--------|-----------|
| COO | Primary domain: front-desk workflow, slot and template governance, training load, no-shows, pilot design; also asked to cover equity of access |
| CISO | Regulated-industry archetype rule: patient-portal authentication, account takeover, audit and detection, vendor defaults on a PHI surface |
| CLO | Regulated-industry archetype rule: HIPAA minimum necessary, accessibility of a patient-facing feature, patient-facing wording, contract and BAA scope |

CEO auto-routed. Operational default (COO, VP Delivery) plus CISO and CLO per archetype; VP Delivery dropped as duplicating the COO lens; CFO, CTO, CAO, VP Sales and CSO excluded (no financial, architecture, people-policy, revenue or research question). No full-activation threshold triggered.


DOMAIN RECOMMENDATIONS

COO -- Operations
  Recommendation: Approve with Conditions
  Confidence: Medium
  Key Finding: The 40 hours and 6 weeks cover the build, not the work that decides success: slot-release rules, template stewardship, backfilled training, hypercare and measured pilot metrics. Phone load may rise before it falls, and the cause of the 18% abandonment is undiagnosed.
  Primary Risk: Unowned slot governance leading to wrong-visit-type bookings, no-show growth and double-booking in clinics already under vacancy pressure; a wrong-visit-type booking is a follow-up-care harm pathway (priority 3).
  Primary Opportunity: A near-zero-capital, reversible pilot that serves priority (2) and produces the uptake and no-show data the institution lacks.

CISO -- Information Security
  Recommendation: Approve with Conditions
  Confidence: Medium
  Key Finding: No new system or data flow, so exposure is bounded, but the change makes an existing portal login more valuable (book, cancel, reschedule, see visit type and provider) and nobody has attested to that portal's MFA, recovery, lockout or logging.
  Primary Risk: Account takeover used to cancel or move real appointments or read sensitive visit detail, undetected because scheduling events may not reach monitoring.
  Primary Opportunity: Forces confirmation of portal MFA and account-recovery strength, which benefits every portal feature, and produces a reusable secure configuration baseline.

CLO -- Legal and Regulatory
  Recommendation: Approve with Conditions
  Confidence: Medium (Legal Risk Rating: Low; Feasible with Conditions)
  Key Finding: No legal reason to block. The real exposure is in configuration defaults: what the portal and its messages display, proxy and minor access, accessibility, and patient-facing wording. Pilot defaults will become enterprise defaults.
  Primary Risk: A misconfigured display, notification or proxy rule repeated across every patient, or a takeover via weak login, becoming a reportable breach.
  Primary Opportunity: Setting reviewed, minimum-necessary defaults now, before expansion to the other 37 clinics.


KEY AGREEMENTS AND DISAGREEMENTS

Agreements:
- Proceed, but only as a conditioned, staged pilot. All three domains say Approve with Conditions at Medium confidence, and all say their conditions must be met before go-live, not after.
- The proposal's load-bearing claims are unverified: "already in the contract at no cost", "easy per-clinic switch-off", "peers use it routinely", and the scope of the 40 hours. All three ask for the vendor and contract paper before the clock starts.
- Reversibility limits ongoing exposure but is not a control: switch-off does not undo a disclosure or takeover that already happened (CISO, CLO). It may also strand booked patients if what happens to existing bookings is undefined (COO).

Disagreements:
- No positional disagreement. The divergence is in where each domain locates the binding risk. The COO places it in operations: uptake, slot governance and staffing. The CISO places it in inherited portal authentication and detection. The CLO places it in configuration defaults and their precedent effect. This is a difference of emphasis, not a conflict, and the conditions are additive.
- One latent tension is cost. The COO says the true work (stewardship, backfill, hypercare) is unbudgeted, and the CISO says the 40 hours may not cover security configuration and testing. The proposal's cost line is understated, but by how much is a factual question that nobody can answer from the file.
- Proxy and minor booking: the CISO and CLO require it verified and tested, while the COO offers "handled or explicitly excluded". This is resolvable; see the synthesis.


CEO SYNTHESIS

Approve with Conditions: proceed as a staged, time-boxed pilot (one clinic first, then the other two). Go-live in each clinic is gated on the prerequisites below; they are non-negotiable, and if a prerequisite cannot be met the date moves, not the condition. Guardian mode asks whether every substantive skeptic concern is addressed. Here it can be, because all three skeptics converge on Approve with Conditions, the downside is bounded to three clinics, and the conditions are mostly document checks and configuration choices that fit inside or slightly beyond the 6 weeks. The CISO's gate carries the most weight. If written confirmation shows portal MFA is not available or recovery rests on a single weak factor, self-scheduling does not go live, and this approval reverts to Oppose until that is fixed. To reduce surface in the first phase, proxy and minor booking is excluded from the pilot unless it can be verified and tested against existing policy and state law within the build. The primary accepted risk is that uptake, and therefore the benefit, is unknown and may be small. In that case the clinics carry added stewardship work for little gain. I accept that risk because the pilot is the only way to get the evidence and the stop rules cap its cost.

Non-negotiable prerequisites before first-clinic go-live:
1. Vendor and contract paper (COO, CLO): written confirmation that the module is in licence at these sites with no usage or enablement fees, that the BAA covers hosted portal scheduling, and that per-clinic disablement carries no penalty. Reference sites with uptake, abandonment and no-show results, plus go-live support terms.
2. Portal security attestation and controls (CISO): MFA available and enforced for accounts that can book or cancel; account recovery not resting on one weak factor; lockout, rate limits and per-account booking and cancellation caps; eligibility and visit-type rules enforced server-side, with a negative test; patient actions logged separately from staff actions and forwarded to monitoring with a named alert owner; the change entered in the HIPAA security risk analysis with a risk owner.
3. Minimum-necessary configuration (CLO, CISO): portal list, confirmations and reminders show date, time, clinic and visit category only, with no reason, specialty or diagnosis-revealing detail; messages follow recorded communication preferences; written confirmation that there is no third-party tracking or analytics script on the scheduling pages.
4. Clinical and operational rules (COO): the visit-type list is signed by the primary-care medical director, excluding visit types that need triage; the established-patient lookback is defined; each clinic has a named slot-governance owner (manager plus provider lead) with recurring stewardship hours; written procedures cover cancellation, reschedule, channel conflict and failed booking; there is a visible phone route for patients who do not use the portal.
5. Accessibility and wording (CLO): vendor conformance documentation, a basic screen-reader and keyboard test, and Legal review of terms, cancellation and no-show wording. The build team writes no bespoke wording.
6. Rollback proven (COO, CISO): per-clinic switch-off demonstrated in test, including what happens to already-booked appointments; the procedure is in the incident runbook and has been tested once.
7. Staffing (COO): training is backfilled and staggered, with 2 to 4 weeks of hypercare and named escalation contacts.
8. Pilot charter (all): metrics by channel are set in advance: uptake, abandonment and call volume, no-shows, wrong-visit-type rework, double-bookings, complaints, and who uses the portal. The current causes of abandonment are diagnosed. Stop triggers are written down: any confirmed takeover leading to a scheduling change, any misdirected disclosure, any proxy-access error, any accessibility complaint with no alternative route, and operational thresholds on no-shows and double-bookings. The charter names who may pull the switch. Clinics two and three go live only after clinic one meets these. The review comes at 3 months. Expansion to other clinics requires a fresh security, legal and operations review and is not automatic, and the three willing clinics are treated as non-representative.

Most Determinative Perspective: CISO. The CISO's condition is the only one whose failure turns the decision from proceed to stop. Operational and legal conditions can be met by scheduling work, while an unauthenticated or weakly recovered portal with a new write capability cannot be accepted at any benefit level in a HIPAA setting. The COO's analysis determines whether the pilot succeeds, but the CISO's determines whether it may start. I would change this view if the attestation shows MFA and logging are already strong. In that case the COO's slot-governance and uptake findings would become determinative.


RECOMMENDED NEXT STEPS

- Obtain contract, BAA and vendor reference and default-configuration paper: Legal with procurement and the COO -- weeks 0-1, before the build starts
- Written portal security attestation (MFA, recovery, lockout, logging, vendor defaults); CEO go/no-go on the result: IT security with the portal owner -- weeks 0-1
- Medical director signs the visit-type list; clinics name slot-governance owners and write slot-release rules: COO with the primary-care medical director -- weeks 1-3
- Build, including security configuration, minimum-necessary display, negative tests, switch-off test and accessibility test; re-estimate the 40 hours rather than drop scope: EHR analyst team with CISO and Privacy Officer -- weeks 1-5
- Legal review of patient-facing wording; HIPAA risk-analysis entry; pilot charter with stop rules approved: CLO, Privacy Officer, COO -- by week 5
- Backfilled, staggered training; clinic one go-live with hypercare; clinics two and three after clinic one passes its checks: COO -- weeks 5-10
- 3-month pilot review across operations, security and legal before any expansion decision: COO, CISO and CLO, reporting to the executive committee -- go-live + 3 months

Open items to confirm (from the CLO, not blocking unless they apply): whether front-desk staff are unionized (notice or bargaining duty for a duty change); whether any payer or state rule governs patient-initiated booking of these visit types; whether the vendor scheduling uses automated recommendation logic (which would bring in the AI governance committee).


ESCALATION NOTE

No escalation to Tier 3 is recommended. The domains agree on position, no full-activation threshold is triggered, and the gaps are factual and closable with documents and tests rather than deep disagreement. Conditional escalation: if vendor or integration checks reveal integration-engine, template-engine or phone-system problems, add the CTO; if delivery-commitment concerns emerge, add VP Delivery. Re-run at Tier 2 with those roles rather than going to Tier 3. A comparison run in Analyst mode would likely reach "proceed as a measured pilot" by a different route, because the main gap is evidence on uptake rather than risk.
