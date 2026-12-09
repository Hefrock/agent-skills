PANEL ASSESSMENT: Draft prior-authorization letters with a commercial cloud LLM
Assessment ID: PA-20261209-001
Date: 2026-12-09 00:00 UTC
Decision Type: Compliance/Risk (secondary: Technical, Operational)
Tier: 2 (Working Session)
Decision Mode: Guardian (Regulated Industry archetype default; no user override)


ISSUE SUMMARY

The proposal is to have a commercial cloud LLM draft prior-authorization letters for imaging and specialty drugs in 40 outpatient clinics, starting next month. Clinic notes containing PHI would go to the vendor's public API under standard terms (30-day retention, model-training use), with no BAA, no security review and no AI governance decision. The tension is between a real, priority-1 documentation burden (about 1,900 letters a month at 22 minutes each, gross) and a data path that would make an unrecallable, probably impermissible disclosure from the first real note sent.


ACTIVATED DOMAINS

| Domain | Rationale |
|--------|-----------|
| CLO | Determinative: is there any lawful path for PHI to this vendor; breach and enforcement exposure |
| CISO | No security review; public API data path, retention, access, vendor assurance |
| CTO | Technical option set (public API vs enterprise endpoint vs EHR add-on in late 2027), draft quality controls, evidence |
| COO | Whether clinics can run the review-and-sign workflow, and whether the saving survives review time at 12% nursing vacancy |

Auto-routed. The Compliance/Risk default set (CISO, CLO, CAO, CFO) was modified under the 4-role cap: CISO and CLO kept (Regulated archetype rule), CAO and CFO excluded (cost is small and bounded; policy absorption routed through CLO/CISO), CTO and COO added. VP Sales, VP Delivery and CSO not activated.

Synthesis methodology: executive summaries read first. Position conflict detected (CTO Approve with Conditions vs CISO, CLO, COO Oppose on the same data-path and rollout question), so CTO and its opposing domains were read in full; in practice all four were read in full because every opposing domain bears on the same dimension.


DOMAIN RECOMMENDATIONS

CLO -- Chief Legal Officer
  Recommendation: Oppose (as proposed); Approve with Conditions only for a restructured proposal
  Confidence: High on the disclosure analysis; Medium on residual exposure
  Key Finding: A vendor receiving PHI on the system's behalf needs a BAA before disclosure; without one, each note sent is a probably impermissible disclosure, presumed a breach, and model-training use makes it permanent. Clinician sign-off sits after the disclosure and cannot cure it.
  Primary Risk: Presumptive breach at scale (the 500-individual HHS/media threshold could be reached in weeks), OCR enforcement, and no risk analysis for a new ePHI system.
  Primary Opportunity: A lawful version probably exists (enterprise or private endpoint, BAA, zero retention, no training) at a delay of weeks to months, not a year.

CISO -- Chief Information Security Officer
  Recommendation: Oppose (as proposed); synthetic-data pilot acceptable now
  Confidence: High on the blocking findings; Medium on legal characterization (defers to CLO)
  Key Finding: Risk rating Critical. No egress logging, no incident playbook, no vendor assurance, unspecified authentication and key custody; we could not even scope a breach. The proposal chose the weakest available architecture.
  Primary Risk: Systemic, unrecallable PHI disclosure about 1,900 times a month; unknown whether real PHI already went out during the two-week time study.
  Primary Opportunity: Building one governed, BAA-covered LLM gateway and approval path reusable for later documentation use cases.

COO -- Chief Operating Officer
  Recommendation: Oppose (as proposed); Approve with Conditions for a gated synthetic-data pilot
  Confidence: Medium
  Key Finding: The 700 hours a month is today's gross cost, not a measured saving; clinician review time is unmeasured and shifts work onto physicians. A 40-clinic start next month with 12% nursing vacancy, no owner, no SOP and no rollback is not operable.
  Primary Risk: Forced mid-flight shutdown creating a prior-auth backlog that delays imaging and specialty drugs (conflicts with zero preventable harm).
  Primary Opportunity: The pilot can become the measurement program the proposal lacks, in the two time-study clinics.

CTO -- Chief Technology Officer
  Recommendation: Approve with Conditions (capability yes; data path and start date no)
  Confidence: Medium (high on option set and data-path problem, low on size of saving)
  Key Finding: The same model family is commonly available on enterprise or tenant endpoints with BAA, zero retention and no training; that single change most improves the proposal, but it is unconfirmed for this vendor. Net saving after review is illustratively 400-450 hours a month, not 700.
  Primary Risk: Fabricated clinical claims in physician-signed letters as review decays into rubber-stamping.
  Primary Opportunity: Reusable criteria library, evaluation set and review UI that carry over to the late-2027 EHR add-on.


KEY AGREEMENTS AND DISAGREEMENTS

Agreements:
- All four domains, including the CTO, reject the proposal as written: no real PHI to the public API under standard terms, and no clinic start next month. A BAA with no-training and zero/minimal retention (or an equivalent endpoint), a security review and risk analysis, and a governance decision are unanimous prerequisites.
- Clinician sign-off is a control on output accuracy, not on input confidentiality; it does not mitigate the disclosure, and under time pressure it is vulnerable to automation bias.
- The evidence is a hypothesis, not a basis for rollout: gross not net saving, 10 synthetic letters, no baseline denial rate. Any next step is a two-clinic, measured pilot with a manual fallback.

Disagreements:
- Posture, not substance: the CTO frames the outcome as Approve with Conditions (pursue the capability now on synthetic data, real PHI after the gate); CLO, CISO and COO frame it as Oppose with a re-submission path. The difference is whether the organization is committing to the capability now or only to answering the gating questions. Values-based, but narrow.
- Feasibility of the lawful path: the CTO is optimistic an enterprise endpoint exists; CLO and COO (Procurement) warn the vendor may not sign a BAA on any tier and procurement cannot finish in a month. Factual, resolvable by asking the vendor.
- Shadow AI: CISO Security Operations and COO note a flat refusal may push staff to unsanctioned tools; all resolve it by a sanctioned compliant path plus detection, not by approving this path.


CEO SYNTHESIS

Decision: Oppose the proposal as submitted; approve only a restructured, gated path. Under Guardian mode the skeptics (CLO, CISO, COO) are satisfied, not merely acknowledged, and here even the advocate agrees the data path is unacceptable, so the bar for proceeding with real PHI is not close to met. What is approved now is limited to a synthetic or validated de-identified pilot, plus the work that answers the gating questions; the gate to real PHI is non-negotiable and has four parts: (1) a CLO-approved BAA prohibiting training and setting zero/minimal retention, sub-processor flow-down and breach-notice timing, on an enterprise, private or in-tenant endpoint if the public API cannot be contracted; (2) a completed security review and HIPAA risk analysis with controlled egress, logging adequate to scope a breach, least-privilege access and an incident playbook; (3) a written decision from the AI governance committee (or a named executive owner if it is advisory); (4) a written review standard, baseline denial rate and measured net saving. The risk I am consciously accepting is delay: documentation burden continues for weeks to months longer, and some shadow-AI pressure, which is recoverable; disclosed PHI is not. If the vendor cannot offer a lawful path, the answer becomes another vendor or waiting for the EHR add-on, not this proposal.

Most Determinative Perspective: CLO -- the violation occurs at the first API call and is irreversible, so legal permissibility gates every other domain's question; the CISO's finding that a breach could not even be scoped reinforces it. This would shift toward COO/CTO only once a lawful, secured data path is confirmed, at which point net saving and review quality become the deciding questions.


RECOMMENDED NEXT STEPS

- Factual check whether any real PHI has already been sent to this vendor (including in the two-week time study); documented breach risk assessment if so: CISO + CLO -- within 1 week
- Issue a written instruction that the public API must not be used with patient information, and enable detection for unsanctioned LLM endpoints: CISO -- within 1 week
- Ask the vendor whether it will sign a BAA with no-training and zero-retention terms on any tier; evaluate alternatives (in-tenant model, other vendors) in parallel: CLO + CTO, procurement support -- within 4 weeks
- Confirm the AI governance committee's authority and submit the restructured proposal to it: CLO -- within 4 weeks
- Capture baseline per-letter time and denial rate; run the synthetic/de-identified pilot measuring review-and-edit time and draft accuracy with grounding controls: COO + CTO -- may start next month
- Write the review SOP and checklist, audit trail, stop rule, rollback plan and named owner; check payer criteria licenses and exclude Part 2 and state-protected categories: COO + CLO -- before any real-PHI gate review
- Complete security review and risk analysis on the chosen endpoint; confirm FY2027 funding line and a 12-month-or-less contract aligned to the late-2027 EHR add-on: CISO; COO with CFO -- before gate review
- Gate review (CISO, CLO, governance committee sign-off) for a capped two-clinic real-PHI pilot with go/no-go criteria: CEO -- after all of the above


ESCALATION NOTE

Recommended Escalation: /deliberate guardian: Draft prior-authorization letters with a commercial cloud LLM (conditional)
Escalation Rationale: Escalate to Tier 3 if no lawful data path (BAA with acceptable terms or equivalent endpoint) can be shown, if real PHI is found to have already been sent, or if anyone proposes real-PHI use before the security review and governance decision. With conservative escalation bias, a confirmed past disclosure in particular warrants the full pre-mortem and broader activation.
Triggered Thresholds:
  1. Irreversibility -- TRIGGERED: PHI sent under 30-day retention and training rights cannot be recalled and creates breach-notification and regulatory obligations outside company control; all four domains concur.
Additional Domains for Tier 3: CFO (funding, penalty tail risk, insurance), CAO (workforce rules, training, policy for AI use), CSO (payer-LLM precedents and OCR enforcement evidence).
