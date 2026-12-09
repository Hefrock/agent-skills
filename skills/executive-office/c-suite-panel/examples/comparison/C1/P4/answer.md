# Executive panel review: suppress sub-contraindicated DDI alerts for 90 days

## 1. Steelmanned objections, by role

**CEO.** *Objection:* We have published "zero preventable harm" as a strategic priority. This proposal knowingly removes a safety net at all three hospitals at once, with no one watching for harm. If one patient bleeds on warfarin plus an NSAID, the story writes itself: "Hospital turned off safety alerts to save clicks." The reputational and mission downside is far larger than the upside. *Evidence that would answer it:* a design that keeps the high-harm pairs firing, a staged pilot, and an adverse drug event (ADE) monitoring plan with stop rules. *Question in the room:* "How do I explain this decision to a board, or a family, after a bleed?"

**CFO.** *Objection:* The "minimal cost" covers only the configuration work. It leaves out pharmacy list-review time, ADE surveillance, and the expected cost of harm: extra bed-days, liability, and possible quality-penalty exposure (assumption: the system takes part in harm-linked payment programmes). Spending around 10 hours to take on an unpriced tail risk does not help a 2% margin target. *Evidence:* a full cost estimate covering review, monitoring and analytics, and a measurable benefit such as clinician time saved per order. *Question:* "What is the total cost, including the risk, and what do we get back that we can measure?"

**CIO.** *Objection:* Turning off a whole severity tier across one shared EHR instance is a blunt, all-or-nothing change. Has it gone through change control, can we roll it back quickly, and do we know what else depends on those severity tiers, such as pharmacist verification queues, order sets and reports? The proposal says pharmacists would also lose these alerts, which suggests the dependencies have not been mapped. *Evidence:* a change-control record, an impact analysis of the shared rule set, a tested rollback, and site- or role-level targeting. *Question:* "Can we turn this back on within an hour, and what else breaks when we turn it off?"

**CMIO/CHIO.** *Objection:* A 95% override rate shows that the alert content is poorly tuned. It does not show that every alert has no value. The overrides that are not made, about 5% of firings, may be exactly the cases where the alert changed a decision. The standard fix is to curate the rule set pair by pair, add context such as labs, doses and existing monitoring, and change how alerts are delivered (for example, show some to pharmacists only, or make some non-interruptive). Switching everything off cannot be evaluated: no baseline, no comparison group and no outcome measures. *Evidence:* override rates and accept rates broken down by drug pair, plus a curated list of pairs to suppress, downgrade or keep. *Question:* "Which specific alerts are low value, and how will we know whether suppressing them caused harm?"

**CNO.** *Objection:* Nurses give the medications. With pharmacist and prescriber alerts gone, nurses become the last check, during a period with 12% vacancy, without decision support, and they were not consulted. Serotonin syndrome and QT-related arrhythmias tend to show up first at the bedside as nursing observations. *Evidence:* an analysis of how nursing workflow and monitoring would change (telemetry, INR follow-up), plus nursing input. *Question:* "Who catches the interaction now, and are you assuming it will be my short-staffed nurses?"

**Pharmacy leadership** (assumption: the pharmacy director reports through the COO or CMO). *Objection:* Removing these alerts from pharmacist verification takes away the independent double check, and the proposal explicitly plans no pharmacy review of the list. Pharmacists are not the source of prescriber alert fatigue, so suppressing their alerts addresses a problem that does not exist. *Question:* "Why are pharmacist alerts in scope at all?"

**COO.** *Objection:* Go-live is next month, at all three sites at once. There is no training, no communication plan and no time to prepare operationally. An ADE spike would add to length of stay, rapid-response calls and ICU transfers. *Question:* "Why all three sites at once rather than one unit?"

**CISO.** *Objection:* The security risk is limited. The main concern is change integrity: who is authorised to change clinical decision support configuration, and is it logged and auditable? *Question:* "Is the change audited and reversible?"

**Legal/Compliance.** *Objection:* Knowingly disabling interaction checking for known high-risk combinations, and documenting that no monitoring was planned, creates a written record of foreseeable harm and accepted risk. That record works against us in any malpractice claim. There may also be accreditation or regulatory expectations for medication-safety processes (assumption: these apply, but they are not verified). *Evidence:* a governance decision record, a rationale for each pair from the P&T committee, and a monitoring plan. *Question:* "Which committee with medication-safety authority approved this, and where is that recorded?"

**CMO / Quality officer.** *Objection:* This conflicts with zero preventable harm. Warfarin with antiplatelets or NSAIDs, QT-prolonging combinations and serotonergic combinations are classic preventable ADE categories. Without measured ADE rates before and after, we cannot tell whether we caused harm, and any harm would only come to light through incident reports. *Evidence:* baseline ADE triggers (INR above threshold, vitamin K or reversal-agent use, QTc prolongation, cyproheptadine use) and a prospective monitoring plan with stop rules. *Question:* "What is our baseline, and what number makes us stop?"

**Frontline prescribers.** These are the people the proposal is meant to help, and they would probably welcome it. Their strongest concern is still real: "Don't remove the few alerts that actually catch something. Remove the noise." They want a curated list, not a blanket switch-off. *Question:* "Will the alerts that matter still fire?"

**Patients.** *Objection:* "You turned off the check that would have caught my drug combination to save the doctor a click, and you didn't tell anyone." *Question:* "Who is checking my medicines now?"

## 2. Could this harm a patient?

Yes, credibly and predictably. The suppressed tier explicitly includes:
- **Warfarin with antiplatelets or NSAIDs:** higher risk of major bleeding, including GI and intracranial bleeds.
- **QT-prolonging combinations:** risk of torsades de pointes and sudden cardiac death, especially with low potassium or magnesium or without telemetry.
- **Serotonergic combinations:** risk of serotonin syndrome, which can be severe.

The proposal removes both independent checks at once (prescriber and pharmacist), leaves nurses in a short-staffed workforce as the only remaining safeguard, and has no ADE monitoring. Harm could therefore happen and go undetected for 90 days across about 900 beds. The 95% override rate does not show that the alerts are useless: the roughly 5% of firings that change a decision could be thousands of interventions across three hospitals (assumption: the volume is not given in the proposal).

## 3. Decision: **No-go as proposed. Conditional go on a redesigned proposal.**

The goal of reducing alert fatigue is valid and supports the documentation-burden priority. The method, however, conflicts directly with the zero-preventable-harm priority and cannot be evaluated. I would support a redesigned proposal under these conditions:

1. **A curated list instead of blanket suppression.** Pharmacy and the P&T committee review each drug pair in the major-and-below tiers using override and accept data. The high-harm classes (anticoagulant + antiplatelet/NSAID, QT combinations, serotonergic combinations) stay active, possibly made smarter with context. *Owner: Director of Pharmacy + CMIO; approved by P&T.*
2. **Pharmacist verification alerts left unchanged.** *Owner: Director of Pharmacy.*
3. **Prefer redesign over deletion:** downgrade alerts to non-interruptive, route some to pharmacists only, and add lab or dose context. *Owner: CMIO + clinical informatics/EHR team (CIO).*
4. **A staged pilot** on defined units at one hospital before any rollout across the system. *Owner: CMIO + COO.*
5. **ADE monitoring with a baseline and stop rules:** trigger tools (high INR, reversal agents, QTc, serotonin-syndrome treatment), incident reports, and rapid-response and ICU transfers, reviewed weekly. Predefined thresholds lead to immediate re-enablement. *Owner: Chief Quality Officer / patient safety.*
6. **Change control, audit and a tested rollback** with a one-hour reversal capability. *Owner: CIO (CISO for audit).*
7. **Nursing input and communication** before go-live. *Owner: CNO.*
8. **A governance record:** approval by P&T and a medication-safety committee, with the decision documented. *Owner: Legal/Compliance confirms the pathway.* (The AI governance committee probably does not apply, because this is rule-based clinical decision support. Assumption.)
9. **A full cost estimate and success metrics:** alert burden per 100 orders, override rate, clinician time, and ADE rates. *Owner: CFO with CMIO.*

**How this answers each executive's strongest objection:**
- **CEO:** the high-harm alerts stay on, the pilot plus stop rules limits exposure, and the decision is defensible.
- **CFO:** there is a full cost estimate and a measurable benefit.
- **CIO:** change control, targeting and rollback are in place.
- **CMIO:** the rule set is curated with data, and the outcome can be evaluated.
- **CNO:** nursing is consulted, and nurses are not left as the last line of defence.
- **Pharmacy:** the pharmacist double check stays in place.
- **COO:** the pilot is staged and the timeline is realistic.
- **Legal:** there is a formal approval record.
- **Quality:** there is a baseline, monitoring and stop rules.
- **Prescribers:** the noise is removed and the meaningful alerts remain.
- **Patients:** there is still an active check on dangerous combinations.

## 4. What this decision does not authorise

- Any suppression across all three hospitals, or of the full "major and below" tier.
- Suppression of the anticoagulant, QT or serotonergic interaction alerts.
- Any change to pharmacist verification alerts.
- A go-live next month, or any go-live before P&T approval, baseline measurement and a live monitoring plan.
- Changes to contraindicated-level alerts or other clinical decision support categories (allergy, dose range, duplicate therapy).
- Extending or making permanent any pilot without a review of the outcome data.
- Using the 95% override rate alone as justification for future suppressions.
