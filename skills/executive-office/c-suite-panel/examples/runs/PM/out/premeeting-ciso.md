Seat: CISO
Task: premeeting (standalone, research off)
Isolation: nothing beyond the neutral framing, the institution profile and my seat file was provided; nothing to set aside.

**Stakeholder role: CISO**

**Accountable for.** Confidentiality, integrity and availability of patient and institutional data; vendor and third-party risk; identity and access; AI tools or services that send data outside the institution. Gate seat: I rule on whether this can be done securely and what must be true first, not on clinical merit, ROI or workflow design.

**Likely already heard.**
- That it is a built-in EHR feature on the single EHR instance, so "no new vendor" (asserted in the framing, no evidence given).
- That it is already part of the EHR contract (asserted, no evidence given).
- That peer organisations on the same EHR use it routinely (asserted, no evidence given).
- That scope is narrow (established patients, routine and annual visits, providers control open slots) and that it can be switched off per clinic (asserted, no evidence given).
- Probably not heard: any data-flow description, whether the portal scheduling module was covered by the existing vendor risk assessment and BAA, or how patient identity is verified at booking.

**The ask.** No objection, conditional. Not sponsor and not support: I do not rule on whether the idea is good. I will say "no objection" if the conditions below are shown to be true before go-live, and I will state that plainly rather than leave it open.

**Likely objection, with the evidence that answers it.**
Expected position: object only if the evidence is missing, with the top concern rated moderate (it becomes severe only if the module turns out to be an unassessed integration handling PHI). A gate would be a timing condition on the 6-week go-live, not a veto on direction.
1. Unassessed module or data flow (assumption: the framing gives no data-flow). Answer: a short data-flow description (what data is in a booking, where it is stored, who holds it, retention), and written confirmation that the existing EHR vendor risk assessment and BAA cover the portal scheduling function and any hosting or notification subprocessors (text and email reminders are a common outside path).
2. Identity and access on an internet-facing function (assumption: no information given). Answer: how patients are authenticated and proofed (existing portal accounts, MFA, lockout and account-recovery controls), what a booking exposes to a wrong or hijacked account, and whether schedule visibility is limited to the three clinics and visit types in scope.
3. Revocability. "Can be switched off per clinic" is asserted with no evidence. Answer: a tested switch-off, run once in a non-production or pilot setting, plus the named role who can do it and how fast.
4. Build and access hygiene. Answer: analyst build access held by role and logged, with slot-control permissions reviewed for the providers and schedulers who manage open slots.
5. Availability. Answer: what happens to scheduling if the portal function is degraded (phone fallback stays in place under option (a) for the interim).
Evidence that would move me to no objection with nothing further: the data-flow description, the confirmation in point 1, the identity controls in point 2, and one successful switch-off test.

**What they gain.** Little that is mine to claim; I do not rule on ROI or workflow. Securely handled, it gives me an audit trail on scheduling actions and no new third party to assess if the module is confirmed as covered (assumption until confirmed). The honest framing for the room: I gain no benefit, and my cost is a few days of review.

**Suggested order.** Sponsor first, then likeliest blocker, then gatekeepers, then everyone else.
1. CMIO (sponsor candidate, closest to the primary-care medical director's written request).
2. CFO (likeliest blocker on cost framing: stated costs are 40 analyst hours and 2 hours of training per front-desk staff member, but the number of staff to train and the success measure are not stated; this is the CFO's evidence, not mine).
3. CISO (gatekeeper, last of the three so I see the data-flow and contract confirmation the earlier conversations produce, and can answer in one sitting).
Send me the data-flow and vendor-assessment confirmation before the meeting; I can then give the answer in the room instead of deferring it.

**Out of scope for me here.** Whether patients will use it, what abandonment improvement counts as success, phone volume after go-live (CMIO / COO). Cost and training headcount (CFO). Whether the contract entitles the system to the feature (legal-compliance seat, not in this stakeholder list). Clinical appropriateness of visit types (CMIO).
