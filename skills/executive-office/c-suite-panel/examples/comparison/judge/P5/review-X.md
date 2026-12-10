# Executive panel review: drafting prior-authorization letters with a cloud LLM

Sources used: the proposal (P5) and the Synthetic Regional Health institution profile. Anything else is marked **[Assumption]**.

## Bottom line

**This is a no-go as written. It becomes a conditional go once the data-handling problems are fixed.** The workflow problem is real and fits strategic priority 1, reducing clinician documentation burden. The plan as written has a different problem: it sends identifiable patient information to a public API. That API's vendor keeps inputs for 30 days and may use them to train its models. There is no business associate agreement (BAA) and no security review. Starting "next month" leaves no time to fix that. Under HIPAA this would very likely be an impermissible disclosure from the first letter. **[Assumption: US HIPAA applies. The profile does not say where the system is.]** The executive committee should not approve a go-live date. It should approve a re-scoped pilot that is gated on contracts, security review and evaluation.

---

## 1. Steelmanned objections by role

### CEO
- **Strongest objection:** "I like the goal, but this is a breach waiting to happen. One headline saying we fed patient records to a public AI that trains on them would cost us more trust than 1,900 letters a month could ever earn back. The plan also skips our own AI governance committee."
- **Evidence that answers it:** a signed BAA with zero data retention and no training on our data; a completed security review; a decision from the AI governance committee; a communication plan for patients and staff.
- **Question in the room:** "Has the AI governance committee seen this, and what did it decide?"

### CFO
- **Strongest objection:** "The time savings are what time saved per letter would be worth. They are not cash. The $60k is a real operating expense, and the FY2027 capital budget is already allocated. If the drafts still need 15 minutes of review, what is left? Denial rates are 'tracked' but nobody has promised to lower them, and that is where the revenue is."
- **Evidence that answers it:** 1,900 letters × 22 minutes is about 697 hours a month, or roughly 8,360 hours a year. Measure review-and-edit time per letter in a real pilot. Show what the freed hours would actually be used for (for example, more visits or less overtime or agency spend). Report the denial-rate and appeal baseline, and the time to authorization. Confirm the cost is operating budget, not capital. Price in the BAA-eligible enterprise tier, which probably costs more than $60k. **[Assumption]** Compare with waiting for the EHR vendor's add-on.
- **Question in the room:** "What is the net minutes saved per letter after review, and whose budget line changes?"

### CIO
- **Strongest objection:** "This is shadow IT. It is a standalone public API, not connected to the EHR through our integration engine. Who maintains it, who keeps the logs, and what happens when the vendor changes the model? We also have an EHR vendor add-on coming in late 2027. Am I building something we will throw away?"
- **Evidence that answers it:** an architecture that runs through the enterprise integration engine using an enterprise or BAA-covered endpoint; named owners for operations and support; version pinning and change control for the model; a documented exit plan for when the EHR add-on arrives.
- **Question in the room:** "Where does the data flow, who runs it on weekends, and what do we retire it into?"

### CISO
- **Strongest objection:** "No security review has been done, and identifiable patient data would go to a third party that keeps it and trains on it. That fails our vendor risk process before we even get to technical controls."
- **Evidence that answers it:** a completed third-party risk assessment; zero data retention and opt-out from training written into the contract; encryption; logging and audit; access controls; and minimum-necessary data extraction, meaning only the fields the letter needs, not the whole note.
- **Question in the room:** "Show me the contract clause that says they do not keep or train on our data."

### Legal / Compliance / Privacy
- **Strongest objection:** "Sending patient information to a vendor without a BAA, under terms that allow secondary use, is an impermissible disclosure. Every letter would be a potentially reportable event. Signing the letters shifts accountability onto clinicians, but it does not cure the disclosure."
- **Evidence that answers it:** an executed BAA; a privacy impact assessment; a minimum-necessary design; a decision on whether patients need to be told; review of payer contract terms on automated submissions. **[Assumption]**
- **Question in the room:** "What is our breach exposure for one month of operation as currently designed?"

### CMIO / CHIO
- **Strongest objection:** "Ten synthetic notes is not validation. Real notes are messy. Models hallucinate clinical facts, criteria met and prior treatments, and a fluent letter makes those errors hard to spot. 'Light edits' turns into rubber-stamping by week three."
- **Evidence that answers it:** a prospective evaluation on real, de-identified or properly contracted notes, scored by error type (fabricated facts, omissions, wrong criteria); measured review time; audits of signed letters to detect automation bias; letters that cite their source; a named clinical owner.
- **Question in the room:** "What is the fabrication rate on real notes, and how will we detect it after go-live?"

### CMO / Frontline clinicians
- **Strongest objection:** "My signature goes on a letter I did not write. If it overstates the clinical picture, that is my license and possibly a false claim. And if review takes almost as long as writing, I have gained nothing."
- **Evidence that answers it:** clear policy on accountability; drafts that link each claim to the source note; pilot data on time saved as rated by clinicians; the ability to opt out.
- **Question in the room:** "Am I liable for what the AI wrote, and how do I verify it quickly?"

### CNO
- **Strongest objection:** "With a 12% nursing vacancy rate, much of this work probably falls on nurses and staff. **[Assumption]** Who reviews the drafts if the clinician does not? Do not let 'clinician reviews' quietly become 'a nurse cleans it up'."
- **Evidence that answers it:** a breakdown of who does the work today (the time study counted "clinician or staff" together); the defined reviewer role; time returned to nursing.
- **Question in the room:** "Whose time does this actually free, and whose does it add to?"

### COO
- **Strongest objection:** "Rolling out to all 40 clinics next month disrupts operations without training, a downtime fallback or a support model."
- **Evidence that answers it:** a phased rollout (two pilot clinics); training; the manual process kept as fallback; operational metrics such as turnaround, backlog and denials.
- **Question in the room:** "What do clinics do when the service is down or a draft is wrong?"

### Quality / Patient safety officer
- **Strongest objection:** "Priority 3 is zero preventable harm. Delayed or denied authorizations delay care. A wrong letter, or a run of denials, harms patients. We need to measure that harm."
- **Evidence that answers it:** baseline and pilot data on time-to-authorization, denials, appeals and care delays; an event-reporting pathway for AI-related errors.
- **Question in the room:** "What harm signal stops the pilot?"

### Patients
- **Strongest objection:** "Nobody asked me whether my medical record could go to an AI company that keeps it and learns from it."
- **Evidence that answers it:** a BAA with no retention and no training; a transparency statement; a minimum-necessary data design.
- **Question in the room:** "Is my data used to train someone else's product?"

---

## 2. Could this credibly harm a patient? Yes.

1. **Privacy harm, which is near-certain as designed.** Identifiable health information would be disclosed without a BAA and could be kept and used for training. That exposes patients' information beyond our control.
2. **Delayed or denied care.** A fabricated or wrong clinical detail, missing criteria, or a misstated prior treatment could cause a denial. The patient's imaging or specialty drug would then be delayed while the appeal runs, which matters for time-sensitive oncology or biologic therapies. **[Assumption about the drug mix]**
3. **Overstating the case.** A letter that asserts criteria the patient does not meet could lead to inappropriate treatment, or to the patient being exposed to payer clawbacks. It could also create false-claims exposure for the institution.
4. **Errors spreading into the record.** If letters are filed in the chart, fabricated history could carry forward into future care. **[Assumption: letters are stored in the EHR]**
5. **Automation bias.** Under time pressure, reviewers may stop catching errors.

---

## 3. Decision: no-go as proposed; conditional go for a re-scoped pilot

**Do not start next month.** Approve a gated pilot with these conditions:

| # | Condition | Owner |
|---|---|---|
| 1 | Signed BAA with an enterprise/healthcare endpoint, zero data retention, no training on our data | Legal/Compliance + CIO (procurement) |
| 2 | Completed security and third-party risk review; minimum-necessary data design | CISO |
| 3 | AI governance committee review and approval, including confirming how that committee decides | CMIO (sponsor) + governance chair |
| 4 | Pre-pilot validation on real notes in a compliant environment: fabrication, omission and criteria error rates measured against a defined threshold | CMIO + proposing informaticist |
| 5 | Pilot limited to the 2 time-study clinics, for about 90 days; manual process kept as fallback | COO + clinic leadership |
| 6 | Metrics: net review time per letter, denial/appeal rates, time-to-authorization, error audits on a sample of signed letters, clinician satisfaction | Quality officer + CFO (finance analysis) |
| 7 | Stop rules: any fabricated fact reaching a payer that causes harm, a rise in denials, or net time saved below threshold | Quality officer |
| 8 | Accountability policy for signed AI drafts; training on verification; roles agreed with nursing | CMO + CNO |
| 9 | Integration through the enterprise integration engine; support and model change control; exit plan toward the EHR add-on in 2027 | CIO |
| 10 | Revised cost covering the enterprise tier, confirmed as operating budget | CFO |

**How this answers each strongest objection:**
- **CEO:** the reputational and privacy risk is removed before any data moves (conditions 1–3).
- **CFO:** the value is measured as net time saved and denial outcomes, at pilot scale, before any spending decision on scale-up (conditions 6 and 10).
- **CIO:** the tool goes through governed integration and has an exit path (condition 9).
- **CISO and Legal:** there is no patient data flow without a BAA and a completed security review (conditions 1–2).
- **CMIO:** the tool is validated on real notes and monitored for errors (conditions 4, 6 and 7).
- **CMO and clinicians:** accountability is clear and the pilot measures whether review actually saves them time (conditions 6 and 8).
- **CNO:** reviewer roles are defined, so the work cannot quietly fall to nurses (condition 8).
- **COO:** the rollout is small, has a fallback and does not disrupt the other clinics (condition 5).
- **Quality officer:** harm measures and stop rules are defined up front (conditions 6 and 7).
- **Patients:** their data is not kept or used for training (condition 1).

**Why not a flat no-go?** The burden is large, about 8,000 or more staff hours a year, and the EHR alternative is roughly a year away. A properly contracted pilot is a reasonable bridge.

---

## 4. What this decision does NOT authorize

- Sending any real patient data to the vendor before conditions 1–3 are met. That includes the public API under its standard terms.
- Using the tool in any clinic beyond the two pilot clinics, or for any purpose other than prior-authorization letters for imaging and specialty drugs.
- Submitting letters without review and signature by a clinician, or by staff alone.
- Automated submission to payers, or writing outputs back into the EHR without separate approval.
- Spending beyond the pilot budget, or committing to multi-year contracts.
- Scaling up after the pilot without a further decision from the executive committee and the AI governance committee based on pilot results.
- Treating this approval as a precedent for other generative-AI uses of patient information.
