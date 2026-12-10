PANEL ASSESSMENT: Suppress inpatient drug-drug interaction alerts below "contraindicated" for 90 days
Assessment ID: PA-20261209-001
Date: 2026-12-09 00:00 UTC
Decision Type: Operational (secondary: Compliance/Risk, Technical)
Tier: 2 (Working Session)
Decision Mode: Guardian (Regulated Industry archetype default; escalation bias Conservative)


ISSUE SUMMARY

The proposal would switch off every inpatient drug-drug interaction alert rated "major" or lower, for prescribers and pharmacists, at all three Synthetic Regional Health hospitals for 90 days from next month. The aim is to cut alert fatigue, since prescribers override about 95% of these alerts. Within that band are warfarin with antiplatelet or NSAID combinations, QT-prolonging combinations and serotonergic combinations. The proposal includes no pharmacy list review and no adverse-drug-event monitoring, and it compares only two options. The core tension is between strategic priority 1 (reduce documentation burden) and priority 3 (zero preventable harm).


ACTIVATED DOMAINS

| Domain | Rationale |
|--------|-----------|
| CLO | Standard-of-care, negligence, accreditation and CMS medication-management exposure, plus governance of who authorizes the change. The archetype emphasizes the Regulatory & Government Compliance Lead. |
| COO | Whether three hospitals can run the change safely: pharmacist workflow, monitoring that does not yet exist, a one-month system-wide go-live and a 12% nursing vacancy rate. COO is the nearest the roster has to a clinical-operations owner. |
| CTO | How the EHR rule set behaves, whether narrower or tiered options are feasible, testing, rollback, and breaking down the 95% figure by class. |
| CSO | The proposal rests on one internal statistic and unspecified literature. Compliance/Risk normally activates the CSO. |

The CEO auto-routed. The default routing union came to about seven roles, so I cut it to four by relevance. CISO was excluded even though the archetype says it is "always activated" for regulated areas, because no information-security or HIPAA question is central. The CTO raised a residual point about change control and access to alert rules, which is noted under next steps. CFO, CAO, VP Delivery and VP Sales were excluded as not engaged. Roster gap: the panel has no CMO, medication-safety officer or pharmacy lead, and the decision's primary domain is clinical. Everything below is provisional until those leaders review it.


DOMAIN RECOMMENDATIONS

CLO -- Chief Legal Officer
  Recommendation: Oppose
  Confidence: High
  Key Finding: The change knowingly removes two independent medication-safety checks for interaction classes with well-known serious-harm potential. It has no clinical approval, no monitoring and no stop rule, and the proposal's own text records that the risk was known and accepted. In litigation or a survey, that text would serve as adverse evidence.
  Primary Risk: Institutional negligence and corporate-negligence claims, possibly involving several patients, with a strong foreseeability case and a risk of punitive or uninsured exposure. Accreditation and CMS survey findings on medication management are also likely.
  Primary Opportunity: A clinically governed tuning process, documented with its alternatives, can be defended. It also answers the criticism that the organization did nothing about alert fatigue.

COO -- Chief Operating Officer
  Recommendation: Oppose (as submitted)
  Confidence: High
  Key Finding: The organization cannot run this safely with its current capacity. Nobody owns harm detection, staffs it or has a trigger for it. Both checks go at once, and all 900 beds switch over in one step during a 12% nursing shortfall. The 10-hour figure covers only the configuration edit.
  Primary Risk: Bleeding, QT and serotonin events surface as ordinary deterioration with no means to detect or attribute them. Configuration rollback is possible, but no stop rule exists, so it would come too late.
  Primary Opportunity: A pilot at one site or unit, with metrics and pharmacist-only review of demoted alerts, would reduce fatigue and build the monitoring capability the organization lacks.

CTO -- Chief Technology Officer
  Recommendation: Oppose (as submitted). The CTO advocates a tiered, class-scoped alternative that keeps pharmacist visibility.
  Confidence: Medium (high on the architectural and monitoring gaps; low on what this EHR's rule engine can actually scope)
  Key Finding: "Major and lower" is a band in the vendor's knowledge base, not a clinical class. The same configuration effort could produce a tuned, tiered alert set. Because the instance is shared, the submitted change has no staged blast radius, no baseline and no means of confirming its effect in production.
  Primary Risk: A single-point-of-failure rollout across three hospitals with an untested rollback. A rule-mapping error could also suppress contraindicated pairs.
  Primary Opportunity: Class-level analytics on overrides and acted-on alerts, plus ADE surveillance in the existing data warehouse. This work is on the critical path of every acceptable option and pays back on later alert decisions.

CSO -- Chief Strategy Officer (Research Dossier)
  Recommendation: Oppose (the evidence contradicts the direction as specified)
  Confidence: Medium. Overall evidence grade is C because everything was recalled without verified retrieval.
  Key Finding: A high override rate is well established as a sign of low specificity. The literature the CSO recalls supports tiering and tuning with clinical review, not wholesale suppression. The CSO recalls no published precedent for blanket suppression that also removes pharmacist visibility. The named classes generally appear on high-priority DDI lists.
  Primary Risk: The decisive datum is missing. Nobody knows whether the 5% of acted-on alerts is concentrated in the three named high-harm classes.
  Primary Opportunity: Breaking down the override and acted-on rates by class would turn the decision from a judgment on aggregate data into one on evidence. It could also justify narrower suppression of low-value subclasses that are genuinely unhelpful.


KEY AGREEMENTS AND DISAGREEMENTS

Agreements:
- All four domains oppose the proposal as submitted, for the same structural reasons. It removes both the prescriber and pharmacist layers for the named high-harm classes. It has no ADE surveillance, baseline, owner or stop rule. It has no clinical or medication-safety approval. It goes live system-wide next month with no pilot.
- All four domains say alert fatigue is real and should be fixed. They also agree the 95% override rate supports tuning, not removal. A rollback that can be done quickly in configuration does not undo harm to a patient.
- All four domains point to the same alternative: class-scoped tiering or tuning, pharmacist visibility kept, a staged pilot, monitoring in place before go-live, and clinical governance. They also support escalation to a clinical medication-safety body or Tier 3.

Disagreements (no opposing positions; these are differences of emphasis and confidence):
- Reversibility. CTO and COO treat fast configuration rollback as the proposal's one real strength, provided it is rehearsed and triggered. CLO treats rollback as legally irrelevant once harm has happened, because the record of knowing acceptance stays. This is a values question about how much a reversible process should count when the outcome cannot be reversed.
- What would change the answer. CSO and CTO say that if the class-level breakdown shows the named classes have high override rates and negligible pharmacist intervention, a narrower suppression could be stronger than it now looks. CLO and COO would keep the named classes out of scope unless pharmacy leadership explicitly decides otherwise. This disagreement is factual and the missing data can resolve it.
- Confidence. CLO and COO are High because their opposition rests on gaps in the proposal's own text. CTO and CSO are Medium because their case for the alternative depends on unverified EHR capability and recalled evidence.


CEO SYNTHESIS

Decision: reject the proposal as submitted. Do not proceed with the next-month go-live. Redirect the work into a clinically governed alert-tuning program. Under Guardian, the skeptics' concerns would decide the outcome on their own, and here even the CTO, who is the panel's advocate, opposes the submitted design. The opposition is unanimous and two of the four domains hold it with high confidence. Any successor proposal must meet each of the following before it reaches go-live, and none of them is optional:
- Pharmacy and medication-safety leadership approve it in writing, with a named authorizer.
- Pharmacists keep visibility of every suppressed class.
- The warfarin, QT-prolonging and serotonergic classes stay out of scope unless class-level data and the clinical body clear them.
- The class-level breakdown of override and acted-on rates is completed first.
- A baseline and ADE surveillance with a stop rule are live first.
- The change is piloted at one unit or site with a rehearsed rollback and canary checks.
- Vendor-contract and insurer diligence is complete.
The risk I am accepting is that alert fatigue persists for some months while tuning is built, and fatigue is itself a safety hazard. That is a survivable cost. A preventable harm event in an unmonitored, documented suppression is not survivable.

Most Determinative Perspective: CLO, closely followed by COO. Because the panel has no clinical voice, the decision turns on whether the organization can defend this change and detect what goes wrong. CLO and COO answered those questions with high confidence from the proposal's own text, and without relying on unverified data. My weighting would shift toward CSO and CTO if a pharmacy-reviewed class-level breakdown arrived, because the remaining question would then be the evidence question of which subclasses are safe to tune.


RECOMMENDED NEXT STEPS

- Stop the next-month go-live and notify the proposer and the EHR build team: Executive committee / CEO -- immediately
- Break down the 95% override rate and the acted-on rate by interaction class, pair, unit and role. Add pharmacist intervention counts and baseline ADE rates for the three named classes: CTO (Data/Analytics) with Pharmacy -- 4 weeks
- Confirm what the EHR can scope (by class, by role, passive versus interruptive display, by site or unit), and confirm rollback mechanics and change-control and access rules for alert edits (CISO consult): CTO with EHR vendor -- 4 weeks
- Put the decision before the pharmacy and therapeutics or medication-safety committee with medical staff leadership, and clarify whether the AI governance committee has any role: COO -- next committee cycle
- Review EHR and drug-knowledge vendor terms, notify or confirm with the professional-liability carrier, and verify the CMS CoP, accreditor and state pharmacy citations: CLO -- before any revised proposal
- Verify the recalled tiering and tuning literature and the high-priority DDI lists, and check whether the institution participates in a national CPOE safety evaluation: CSO -- 4 weeks
- Write a revised, costed proposal that evaluates all the alternatives (tiering, subclass tuning, pharmacist-only review, display mode, single-site pilot) against leaving things as they are: proposer with COO -- after the data and committee review


ESCALATION NOTE

Recommended Escalation: /deliberate guardian: clinically governed alert-tuning program to replace wholesale suppression of non-contraindicated DDI alerts. Escalate before any revised version goes live, alongside clinical medication-safety committee review rather than in place of it.
Escalation Rationale: The panel is unanimous, so the disagreements are not deep. Two escalation criteria still apply under a Conservative bias. Missing domains matter: no clinical, pharmacy or medication-safety voice exists on the roster, and CISO was excluded although change control on alert rules is now a live item. The stakes are also higher than the proposal's 10-hour framing suggests: harm cannot be undone, the change is system-wide on one EHR instance, and a pre-mortem on the revised design is warranted. The rejection of the current proposal does not need Tier 3. The revised design does.
Triggered Thresholds: None formally triggered. On the diagnostic questions as written, the configuration is reversible. The consequences are not, and that gap is the reason for this note.
Additional Domains for Tier 3: CISO (change control and audit trail for clinical decision-support rules), CAO (clinician communication and adoption), CFO (true program cost and quantified liability tail). Clinical leadership (pharmacy, medication safety, CMO-equivalent) must be supplied from outside the roster.
