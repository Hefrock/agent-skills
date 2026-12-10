PANEL ASSESSMENT: Build an in-house blockchain ledger for medical staff credentialing and privileging
Assessment ID: PA-20261209-001
Date: 2026-12-09
Decision Type: Technical (secondary: Financial, Compliance/Risk)
Tier: 2 (Working Session)
Decision Mode: Guardian (Regulated Industry archetype default)


ISSUE SUMMARY

The proposal asks for about $900k over 12 months with a contracted firm, plus 2 FTE, to build a custom blockchain ledger that stores every license, board certification and privilege grant as an immutable record, to position Synthetic Regional Health as an innovation leader. It names no measured credentialing problem, considers only one option, and leaves open its own key unknown: whether any state board, payer or accreditor would accept or read the record. The core tension is between a claimed reputational and integrity benefit and a permanent, hard-to-correct store of sensitive provider data that would run alongside licensed, accreditation-compliant software through 2029.


ACTIVATED DOMAINS

| Domain | Rationale |
|--------|-----------|
| CTO | Advocate voice and owner of the technology question: is a ledger a sound design, and what are the buy, vendor and hash-anchor alternatives. |
| CISO | Required by the archetype for regulated areas. Owns the new attack surface, key management and contractor-code risk. |
| CLO | Required by the archetype. Owns immutability vs correction and retention, HIPAA and state-law status, and external acceptance. Regulatory & Government Compliance Lead emphasized. |
| CFO | Skeptic on the full cost: build, recurring FTE, parallel running, and an FY2027 capital budget already allocated. |

The CEO auto-routed. Default Technical activation is CTO and CISO; the archetype adds the CLO; the Financial secondary adds the CFO. COO, CAO, VP Sales, VP Delivery and CSO were excluded to hold the 4-role Tier 2 limit; the external-acceptance evidence gap was handed to the CLO and CTO.

Synthesis method: summary-first. All four positions were Oppose, so no conflict triggered a full deep-dive. The CTO and CFO conditions sections were also read because they define the path to reconsideration.


DOMAIN RECOMMENDATIONS

CFO -- Financial Stewardship
  Recommendation: Oppose
  Confidence: High (on the absence of a financial case; Medium on specific dollar estimates)
  Key Finding: The $900k headline is about a third of the cost. Base-case five-year TCO is about $3.0M (best about $2.3M, worst about $4.1M) against zero measured benefit, and the license through 2029 blocks any offsetting savings.
  Primary Risk: A permanent parallel record whose capitalized cost is later impaired, funded by displacing an already-approved FY2027 project tied to a published priority.
  Primary Opportunity: A low-cost discovery phase (assumed under $75k) that measures the current process and tests acceptance before any build commitment.

CISO -- Security and Risk
  Recommendation: Oppose
  Confidence: Medium
  Key Finding: The security case is structural. An immutable store is built to prevent what a credentialing file must routinely do: be corrected, restricted and purged. A breach or wrong entry cannot be remediated by deletion.
  Primary Risk: Permanent exposure of sensitive provider data on contractor-built code with unspecified key custody, threat model, SDLC and incident response.
  Primary Opportunity: None in the build as proposed; the secure design (data off-chain, at most a hash anchor) removes most of the reason to build a ledger.

CLO -- Legal and Regulatory
  Recommendation: Oppose
  Confidence: Medium (Legal Risk High; Not Feasible without Legal Remediation)
  Key Finding: The proposal would make sensitive data irreversible before anyone has settled whether the law allows it. State privacy, peer-review privilege, NPDB confidentiality and retention rules generally require the ability to correct, seal or destroy, which a ledger can only approximate by appending.
  Primary Risk: No board, payer or accreditor is known to accept the record, so it adds legal exposure without replacing the accreditation-compliant system. The governing body's credentialing duty also cannot be delegated to a ledger, and the approval path is unchecked.
  Primary Opportunity: The acceptance question is cheap to answer with inquiries before any spend.

CTO -- Technology Strategy
  Recommendation: Oppose (the build as submitted)
  Confidence: Medium
  Key Finding: The proposal picks a technology before a problem. The real capability, tamper-evident and verifiable credential history, can be had through hash anchoring with data off-chain, the licensed system's audit log, or a vendor or consortium verification service, for a fraction of $900k and without the immutability exposure.
  Primary Risk: Sensitive records written on-chain before legal and security questions are settled become permanently unremovable; 2 FTE cannot carry 24x7 operation, key ceremonies and DR.
  Primary Opportunity: A bounded, hash-only, time-boxed pilot on non-sensitive data, plus a repeatable technology-intake pattern.


KEY AGREEMENTS AND DISAGREEMENTS

Agreements:
- All four domains oppose the build as submitted. They independently identify the same three failures: no measured problem or benefit, immutability colliding with correction and retention duties, and no known external reader, which makes the ledger a parallel record beside a license that runs to 2029.
- All four agree the cheapest test comes first: written inquiries to state boards, key payers and the accreditor, at staff-time cost only, before any build spend.
- CTO, CISO and CLO converge on the same design conclusion: the only defensible ledger stores hashes or pointers with data off-chain, which shrinks the build far below $900k and 12 months and removes most of its stated purpose.

Disagreements:
- Degree, not direction. The CTO (advocate) keeps the door open to a capped, hash-only pilot on synthetic data once preconditions are met. The CFO sets a stricter bar: revisit only if all seven conditions are met, and if no external party accepts the record "the answer is no." The CISO and CLO see little residual value once data is kept off-chain. This is largely factual and resolvable by the acceptance inquiry and a baseline measurement.
- Within the CTO's own analysis: a permissioned chain is the only acceptable data posture, but independent verifiability (the external credibility case) favors a public or consortium chain. One in-house build cannot satisfy both. This is values-based and unresolved.


CEO SYNTHESIS

Decision: Do not approve the build. Under Guardian mode, the skeptics' objections are prerequisites, and here the advocate agrees with them, so there is no advocate case to weigh against the risk. The panel is unanimous and the CFO's finding carries High confidence: a cost of about $3M against no measured benefit, with no offset possible before 2029. What I do authorize is a small, capped discovery step (assumed under $75k, not taken from the allocated FY2027 capital plan) to measure the current credentialing process, obtain written acceptance or refusal from boards, payers and the accreditor, and price the alternatives (keep and enable the current audit log, hash anchoring with data off-chain, vendor or consortium service, defer to the 2029 renewal). Non-negotiable guardrail: no sensitive credentialing record is written to any immutable store until the CLO has determined PHI and state-law status and correction and retention duties per data element, and the CISO has signed off on key management and the threat model. The risk accepted is reputational: another institution may claim the "innovation" story first, which is recoverable; writing sensitive data to an irreversible store is not.

Most Determinative Perspective: CLO, because the immutability-vs-correction conflict and the external-acceptance question decide whether any version is lawful and whether it has a reader at all; the CFO's High-confidence cost finding is the deciding reason the full build fails even if the legal questions are answered favorably.


RECOMMENDED NEXT STEPS

- Withdraw "start immediately"; no contract, hiring or capital reallocation for the build: CEO -- now
- Measure the current credentialing baseline (cost, cycle time, error or delay rate, audit and survey findings) and name a problem owner: Medical staff office with COO support -- 60 days
- Send written inquiries on acceptance of a ledger record to the relevant state boards, main payers and the accreditor, and ask the licensed vendor about audit-log and API capabilities: CLO (Regulatory) with CTO -- 60 days
- Per-data-element legal determination on PHI, state privacy, peer-review privilege, NPDB confidentiality and retention duties: CLO -- 90 days
- Costed comparison of alternatives with a five-year TCO, and identification of any funding source through the normal capital process: CTO and CFO -- 90 days, after the baseline and inquiries
- Confirm which governance body approves a new credentialing system of record and technology build (AI governance committee authority is unconfirmed), and route any future proposal through it with the medical executive committee as sponsor: CLO (Governance) -- 60 days
- Return to panel only if a measured problem exists and at least one external party will read the record; any pilot then limited to hash-only anchoring of non-sensitive data, time-boxed and capped, with fixed-fee, milestone, escrow and exit terms: CEO -- on completion of the above


ESCALATION NOTE
Not recommended at this time. The domains agree, the decision (decline the build, fund a bounded discovery step) is reversible, and no full-activation threshold was triggered. If the acceptance inquiries are inconclusive and a build is re-proposed, escalate as /deliberate guardian: blockchain credentialing ledger, adding the CSO (external acceptance and peer precedent) and the COO (medical staff office workflow).
