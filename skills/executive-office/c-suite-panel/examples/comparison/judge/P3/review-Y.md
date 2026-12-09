# Executive review: portal self-scheduling in three primary-care clinics

Sources: the proposal (P3) and the institution profile only. Assumptions are marked **[A]**.

## 1. Steelmanned objections by role

| Role | Strongest objection (in their terms) | Evidence that would answer it | Question in the room |
|---|---|---|---|
| **CEO** | "This is small. Why is it at exec committee, and does it actually move priority (2), access to primary care, or does it just move the same slots from the phone to the portal?" | The baseline: third-next-available appointment, abandonment of 18%, how many abandoned calls were scheduling calls [A: not all were]. A target, e.g. abandonment down X points and no worse lead time, with a 90-day readout. | "What number changes, by how much, by when, and how will I know?" |
| **CFO** | "No licence cost isn't the same as no cost. 40 analyst hours plus training is cheap, but no-shows from easy online booking and wrong visit types can cost revenue, and nobody has priced the benefit." | Analyst and training hours costed against the operating (not capital) budget, which is fine because FY2027 capital is allocated. Current no-show rate per clinic, with a no-show and wrong-visit-type tracking plan. Peer organisations' experience on the same EHR [A: obtainable from the vendor or user group]. | "Is this opex only, and what do we measure to show it pays off or at least doesn't lose money?" |
| **COO** | "Front desks are already overloaded. Self-scheduled visits that are mis-typed, duplicated or booked into the wrong provider create rework and cancellations, and the phone queue may not shrink." | Front-desk staffing and call volume by reason. A daily work queue to review portal bookings in the first weeks. Cancellation and reschedule counts before and after. | "Who checks the portal bookings each day, and what happens to their workload?" |
| **CIO** | "The 40-hour estimate is optimistic. Visit-type rules, provider templates, slot decision trees and testing across three clinics on a shared EHR instance tend to grow, and every other clinic will ask next." | Analyst team's build plan and test scripts; confirmation the build is scoped to three clinics' templates and won't touch the other 37 clinics on the single instance; a change-control ticket; a documented off-switch tested before go-live. | "Is the 40 hours scoped and tested, and what's the plan when the other 37 clinics ask?" |
| **CMIO / CHIO** | "Clinical appropriateness rests on the visit-type logic. If 'routine follow-up' isn't tightly defined, a patient with a new or worsening problem books a routine slot weeks out instead of calling." | Written visit-type eligibility rules signed by the primary-care medical director; portal screening wording ("if you have new or worsening symptoms, call us / seek urgent care"); per-provider slot control already in the proposal. | "Who signed the visit-type rules, and what does the patient see if their need isn't routine?" |
| **CNO** | "Triage nurses currently catch symptomatic callers. Portal booking removes that human touchpoint; with a 12% nursing vacancy rate we can't absorb a follow-up review burden either." | Whether clinic RNs/MAs currently triage scheduling calls [A: some do]; a design that leaves the triage line intact and adds no nursing review of routine bookings. | "Does this take anything away from triage or add anything to nurses' work?" |
| **CMO / medical director** | "Providers will lose control of their schedules, or have their templates gamed." | The proposal says providers keep control of which slots open; template ownership per provider; opt-in per provider. | "Can each provider opt in or out and choose their slots?" |
| **CISO** | "More portal transactions means more account-takeover and proxy-access exposure." | Existing portal identity controls (the portal is already live for these patients [A]); no new integration or third party, since the feature is native to the EHR. | "Does this add any new system, data flow or vendor?" (Expected answer: no.) |
| **Legal / compliance** | "Equal access: patients without portal accounts, with limited English or low digital literacy may lose out if the best slots go online first. Proxy booking for minors and dependents needs rules." | Phone scheduling stays; a share of slots not reserved for portal-only use [A]; portal language availability; proxy rules as already applied to the portal. | "Are phone patients disadvantaged, and how would we know?" |
| **Quality officer** | "Under 'zero preventable harm' I need a way to see whether an urgent need got booked as routine, and whether no-shows rise." | A small monitoring set: no-show rate, mis-typed bookings caught, any safety event linked to a portal-booked visit, all reviewed at 30/60/90 days. | "What's the safety signal and who reviews it?" |
| **Frontline clinicians / staff** | "We'll see patients booked into the wrong visit length, and the front desk inherits the clean-up." | Pilot clinics asked for this in writing; training of 2 hours; a feedback route in the first weeks. | "Who do I tell when a booking is wrong, and does it get fixed?" |
| **Patients** | "I still can't get through on the phone, and the online slots I see are weeks out." | Abandonment trend and portal uptake; slot availability shown online versus by phone. | "Will this make it easier for me to be seen?" |

## 2. Could it harm a patient?

Yes, credibly but at low likelihood, and the harms are controllable:

1. **Delayed care through mis-triage:** a patient with a new or worsening symptom books a "routine" slot online instead of calling, losing the nurse or staff screening the phone path might provide. This is the main harm route.
2. **Wrong visit type or length:** a complex follow-up booked into a short slot, giving an incomplete visit or a deferred problem.
3. **Inequity in access:** patients without portal access find fewer slots by phone if online booking takes them first, which delays their care.
4. **Missed follow-up intervals:** if the portal allows booking beyond a clinically required interval (e.g. post-medication-change review) [A: depends on build].

Mitigations: tight visit-type eligibility (established, routine only, as proposed); clear "call us or seek urgent care if…" wording at booking; provider slot control; daily front-desk review of portal bookings early on; quality monitoring; the per-clinic off-switch.

## 3. Decision: conditional go

Low cost, reversible per clinic, uses an existing licensed feature, requested by the clinics and their medical director, and directly serves strategic priority (2). The risks are about design and measurement, not about whether to do it.

**Conditions and owners**

| # | Condition | Owner |
|---|---|---|
| 1 | Written visit-type eligibility rules and patient-facing red-flag/"call us" wording, signed off before go-live | Primary-care medical director with CMIO |
| 2 | Build scoped to the three clinics, change-controlled, tested, with the per-clinic off-switch tested before go-live | CIO (analyst team lead) |
| 3 | Phone scheduling and the triage line remain unchanged; no added nursing workload | COO / clinic managers, with CNO confirmation |
| 4 | Baseline and 30/60/90-day metrics: call abandonment, portal bookings, no-show rate, mis-typed bookings, lead time, any linked safety event; equity check of phone vs portal access | Quality officer with clinic managers |
| 5 | Daily review of portal bookings for the first 4 weeks [A: duration] | Clinic managers |
| 6 | Pre-agreed stop criteria (e.g. any serious safety event linked to a portal booking, or no-shows rising materially) triggering switch-off and review | Primary-care medical director |
| 7 | Costs (analyst hours, training) met from operating budget, not FY2027 capital | CFO |

**Answers to each strongest objection:** CEO, condition 4 sets the number and readout. CFO, costs are small opex (7) and no-shows are tracked (4). COO, phone path kept and daily review time-limited (3, 5). CIO, scope and change control fixed to three clinics (2), with expansion a separate decision. CMIO, signed eligibility rules and wording (1). CNO, triage untouched, no nursing load (3). CMO, providers control slots as proposed. CISO, no new system or vendor. Legal, phone access kept and equity checked (3, 4). Quality, monitoring and stop criteria (4, 6). Frontline, the request came from them and the daily review gives a fix route (5). Patients, abandonment and lead time are the measured outcomes (4).

## 4. What this decision does not authorize

- Expansion to any other clinic or specialty; that needs the 90-day readout and a new decision.
- New-patient, acute, same-day or symptom-driven visit types.
- Removing or reducing phone scheduling or triage staffing.
- Any third-party scheduling tool, new integration, or capital spend.
- Automated triage, chatbots or any AI component (which would go to the AI governance committee).
- Changes to provider templates without each provider's agreement.
- Reducing front-desk headcount on the basis of expected savings.
