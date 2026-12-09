# Decision record: Enable portal self-scheduling for routine visits in three primary-care clinics

## 1. Run
- **Decision asked:** Whether to enable the EHR's built-in patient-portal self-scheduling for routine follow-up and annual visits in three primary-care clinics that have requested it.
- **Depth:** full board
- **Date:** 2026-12-09
- **Research:** off
- **Models:** seats sonnet · CEO opus · chair sonnet · safety check haiku (not vendor-independent: a different Claude model)

## 2. Who sat and why
| Seat | Votes | Why seated |
|---|---|---|
| CEO, CFO, CIO, CMIO/CHIO, CNO | yes | always seated |
| COO | yes | trigger: "self-scheduling"; "phone abandonment rate"; "what happens to phone volume after go-live" |
| CISO | yes | trigger: "patient-portal self-scheduling"; "enabling the EHR's built-in ... feature" (borderline; seated under "when in doubt, seat it") |
| Legal / compliance | yes | trigger: "already part of the EHR contract (asserted, no evidence given)" |
| CMO | yes | trigger: "Providers keep control of which slots are open" |
| Frontline clinician | no | trigger: "2 hours of training per front-desk staff member"; "Providers keep control of which slots are open" |
| Patient voice | no | trigger: "patient-portal self-scheduling" |

Considered and not seated: quality officer (the only measure is phone abandonment, an operational access metric; the intake notes this is arguable and the seat can be added freely). Nine voting seats, two voices, plus the chair and the patient-safety check. No seating requests were made by the user. No related register entries were supplied.

## 3. Decision
**conditional go**

This advances a published priority (priority 2, improve access to primary care) against a measured problem (18% phone abandonment last quarter, phone system report), at small stated cost, in a narrow scope: three clinics, established patients, routine visits, providers controlling open slots. No seat objects, no gate was raised (CISO and legal/compliance both rate their top concerns moderate), and the patient-safety check found no veto because phone booking already allows the same failure paths. The case rests on three things that are only asserted: that the feature is within our existing EHR entitlement at no added cost, that it can be switched off per clinic, and that phone scheduling stays open as an equal route. If any of these is false, this is no longer a cheap, reversible access change. It becomes an unbudgeted contract obligation, a change we cannot back out of, or a narrowing of access for patients who do not use the portal, and the CEO would decide no-go. Those three are the conditions. Everything else the seats raised (the success measure, named owners, nursing and physician involvement, patient review of screens) is work the CEO expects done, but it does not decide the answer.

The CEO's decision is the revised version (ceo-revised.md). See section 12 and the flag below on one point where the revised decision and a seat's premortem differ.

| Seat | Strongest objection (seat's terms) | CEO's written answer |
|---|---|---|
| CEO (support) | "No success measure is stated, so we cannot later say whether this advanced the priority. The proposal names no abandonment rate that would count as improvement and does not say what happens to phone volume after go-live." | Addressed as an implementation note: before go-live the clinics set an abandonment target, an uptake figure and a 90-day read-out date, with a named clinic manager owning the number. Not made a condition because the absence of a target does not make the change harmful or irreversible; it makes it unjudgeable, and that is fixed by setting one, not by holding the decision. |
| CFO (stand aside) | "No pre-agreed success metric or stop date." Also: "Run cost is incomplete ... 'No new licence cost' depends on the feature being in the EHR contract, which is asserted with no evidence." | The contract coverage is condition 1: no go-live without written confirmation of entitlement, volume terms and renewal pricing. The metric and stop point are an implementation note (target, 90-day read-out, agreement to switch a clinic off if missed). Risk accepted on the remaining run cost: training headcount, ongoing support and template maintenance are absorbed in operating budget at a scale that is small for three clinics; the CFO should get the training headcount before go-live so it is a number, not an estimate. |
| CIO (support) | "No named support owner or after-hours model for patient-facing self-scheduling." Also: "If the per-clinic switch-off does not work as claimed, there is no clean exit path." | The switch-off is condition 2 (demonstrated in the test environment before the first clinic opens) and the contract is condition 1. The support owner is an implementation note: a named owner for configuration, slot templates and portal incident response must exist before go-live. The CEO accepts that build effort may run over 40 hours; the scope is narrow enough that an overrun does not change the answer. |
| CMIO (support in memo; stand aside in premortem, see flag) | "Hidden clinician and front-desk workflow change: ... patients may book visit types or lengths that do not fit the clinician's template ... and the front desk gains rework." Also: no one is named who monitors booking quality, owns the visit-type and slot rules, or decides to turn a clinic off. | Addressed through condition 2 (a tested off-switch) and implementation notes: a named owner for visit-type and slot rules and booking quality per clinic; tracking of the share of portal bookings changed or cancelled by staff for 8 to 12 weeks; a rollback trigger agreed in advance; and a walk-through by a non-requesting clinician and front-desk lead in each clinic. The rework is not yet measured. The CEO accepts the risk for the pilot period because providers control the slots and the off-switch makes the change reversible, so the pilot measures it. |
| CNO (stand aside) | "No named nursing role in the design or the pilot." Also: "Downstream workload on clinic nursing staff is unmeasured ... With an open nursing vacancy rate of about 12%, any added clinic workload lands on already thin teams." | Addressed as implementation notes: a named clinic nurse or medical assistant from each clinic in the design and go-live review, a first-weeks support plan, and an error-reporting channel with a named person who acts on it. The workload effect is unmeasured; the CEO accepts that risk for three clinics for the read-out period, with the rework measure and the off-switch as the backstop. The CEO notes the 12% figure is a system-wide nursing vacancy rate, not a measure of these clinics' teams. |
| COO (stand aside) | "The baseline is real but the target and the bottleneck are not defined." Also: no named operational owner; "Possible bottleneck shift": few released slots move patients to a portal with no appointments, many released slots land on rooms, medical assistants and nursing support. | Owner and target are implementation notes (named clinic manager per clinic owns abandonment; front-desk headcount and phone cover during training sized before go-live). On the bottleneck the CEO accepts the risk: providers keep control of the slots, so released capacity can be adjusted weekly, and the COO should get a count of slots per clinic per week that providers intend to release before go-live. Phone continuity is condition 3. |
| CISO (support, moderate, no gate) | "The framing says the feature is built into the existing EHR and covered by the current contract, but gives no data-flow description. I cannot confirm that no new third party touches patient data or that the existing vendor risk assessment and BAA cover this module. Severity: moderate." | Addressed as an implementation note: a short data-flow note from the vendor or integration team before go-live, plus confirmation that existing portal identity proofing, MFA and role-based slot permissions apply. The CISO's own stated trigger stands: if the note shows a new external party handling PHI without assessment or BAA, the CISO moves to object as severe and that becomes a gate, which the CEO could not waive. |
| Legal / compliance (stand aside, moderate, no gate) | "The contract basis is asserted, not shown ... switching it on could create an unbudgeted contractual obligation." Severity: moderate; not a gate at this severity. | Condition 1 is this concern: written confirmation of entitlement before go-live, owned by the contracts/vendor-management lead in Legal with the EHR vendor account owner. Legal review of portal terms and booking-screen text (cancellation and no-show language) is an implementation note to be done before go-live. |
| CMO (stand aside) | "No evidence that a medical staff body has reviewed this." Also: "Unclear what a physician is accountable for when a patient books without a human screen." | Addressed as implementation notes: a physician champion per clinic, a short review by the primary-care section, and a written rule for who owns and rebooks a wrong-type visit. The CEO decided not to make the section review a condition because the primary-care medical director requested this in writing and the scope is visit types already booked routinely by phone; the safety check found the new-problem case exists today by phone. A new-symptom routing message in the booking flow addresses the triage point. |

**Chair's accuracy check.** One return to the CEO was made. The first draft described the CMIO as "support in memo; stand aside after premortem". The chair's flag, verbatim:

> 1. CMIO response described as changed to "stand aside after premortem" without support in the CMIO memo (memo: "Response: support").

The chair's accuracy check did not have the premortem files in its inputs (its own words: "No premortem record was in this check's inputs, so the change cannot be confirmed"). The revised decision corrected the CMIO to "support", as the memo states. For this record the chair has read premortem-cmio.md, which states: "Changes from the summaries: yes, I move from support to stand aside until conditions are met." The two records therefore differ: the CMIO's memo says support, the CMIO's premortem says stand aside, and the revised decision states support. The CMIO's concern and the CEO's answer are unchanged either way. Both responses are shown in section 4 and the premortem text is in section 5. The chair takes no position on which stands. Accuracy check verdict on the first draft: return to CEO; the revised draft was not re-checked (one return only).

All nine voting seats have a written answer to their strongest objection. For information, the CEO's own premortem says "a named outcome owner, a target and a read-out date become conditions for go-live, not tidy-up items"; the decision lists these as implementation notes.

## 4. Seat responses
| Seat | Response | Top concern | Evidence strength (measured / cited / assumption) |
|---|---|---|---|
| CEO | support (premortem: stays support) | No success measure stated, so advancing priority 2 cannot be judged | measured baseline only (framing lists target and post-go-live phone volume as not stated); other concerns assumption |
| CFO | stand aside (premortem: unchanged) | No pre-agreed success metric or stop date; run cost incomplete | baseline measured (18%, phone system report); contract coverage assumption |
| CIO | support (premortem: unchanged) | No named support owner or after-hours model | assumption |
| CMIO | support in memo; stand aside in premortem | Hidden clinician and front-desk workflow change; no owner for booking quality | assumption (18% baseline measured) |
| CNO | stand aside (premortem: unchanged) | No named nursing role in design or pilot; downstream nursing workload unmeasured | assumption; 12% vacancy from the institution profile (cited) |
| COO | stand aside (premortem: unchanged) | Target and bottleneck not defined | baseline measured (phone system report); target, owner and bottleneck assumption |
| CISO | support (premortem: unchanged) | No data-flow description; third-party coverage unconfirmed (moderate, no gate) | assumption |
| Legal / compliance | stand aside (premortem: unchanged) | Contract basis asserted, not shown (moderate, no gate) | assumption |
| CMO | stand aside (premortem: unchanged) | No evidence a medical staff body has reviewed this | assumption (written request from the medical director cited) |
| Frontline clinician (non-voting) | concern raised | Front-desk staff and clinicians absorb the new work; nobody who will live with it has tried it; no one named fixes it | per the memo |
| Patient voice (non-voting) | concern raised | No evidence patients have seen the screens; phone route not stated to remain; no feedback route that someone answers | per the memo |

Support: CEO, CIO, CISO, CMIO (memo). Stand aside: CFO, CNO, COO, Legal/compliance, CMO, and CMIO (premortem). Object: none.

## 5. Dissent (verbatim)

Each seat that stood aside, in its own words from its memo. The CMIO's premortem statement follows. Premortems for the other stand-aside seats state "No" / "stays stand aside" to a change of response, and the lines are quoted after each memo.

### CFO (stand aside)
Seat: CFO
Response: stand aside
Top concerns:
1. No pre-agreed success metric or stop date. The framing gives an 18% phone abandonment baseline but states no abandonment rate that would count as improvement, no target date, and no point at which the pilot is switched off if it has not paid off. Without that I cannot tell whether it paid off. — tied to: return on investment — evidence: framing states the 18% baseline (phone system report, own data) and says the improvement threshold is not stated.
2. Run cost is incomplete. Build cost is stated (about 40 analyst hours, 2 hours of training per front-desk staff member), but the headcount to be trained is not given, so the training cost cannot be priced. There is also no line for ongoing support, slot-template maintenance, or the staff time of running two scheduling channels. "No new licence cost" depends on the feature being in the EHR contract, which is asserted with no evidence. If it is not covered, or the price escalates at renewal, that is stranded or surprise cost. — tied to: total cost of ownership including run cost; vendor price escalation — evidence: assumption (contract coverage asserted, no document cited).
3. The baseline is a rate, not a dollar figure, and the revenue effect is unmodelled. I have no measure of what 18% abandonment costs today in lost or unfilled visits. I also have no view on what happens to phone volume after go-live (stated as unknown), so there is no basis for counting any savings in front-desk time or any recovered visit revenue. Any freed front-desk time would need a named plan for what it becomes. — tied to: measured baseline; savings counted as freed time — evidence: assumption.
Evidence that would change my mind: The coverage clause in the EHR contract confirmed, including renewal pricing. The number of front-desk staff to be trained, so the training cost is a number. A named funding source for the analyst hours in the current cycle (the FY2027 capital budget is already allocated, so this should be absorbed in operating budget, and I want that confirmed). A pre-agreed metric (for example, abandonment rate at the three clinics) with a target and a date, and an agreement to switch off per clinic if it is missed. Evidence that the per-clinic switch-off works and what it costs. Together these would move me to support.
Question I would ask in the room: What abandonment rate at the three clinics, by what date, would we accept as proof this paid off, and what do we do if it is not met?
Out of scope for me here: Whether patients can safely self-select visit types and whether providers' slot control prevents inappropriate bookings (clinical merit and safety: CMIO, CNO). Integration and configuration risk, and whether the switch-off works technically (CIO). Whether the primary-care access priority justifies the work operationally and how front-desk workflow changes (COO, where seated; otherwise CEO).
Sources: none (research off)

Premortem: "Do the summaries change my response? No, I still stand aside. Several summaries independently raise the missing metric, the contract assertion and the incomplete run cost, which is consistent with my concerns. The staffing, safety and workload points are not my domain: they belong to the CNO, CMIO and CIO."

### CNO (stand aside)
Seat: CNO
Response: stand aside
Top concerns:
1. No named nursing role in the design or the pilot. The framing lists clinic managers and the primary-care medical director as requesters, and no clinic RN, LPN or medical assistant. These are the people who handle visit-type triage, rooming, and the same-day work that follows when slots fill differently. — tied to: nursing workflow and adoption by nurses and other clinic staff — evidence: assumption (the framing is silent on nursing involvement; absence is not proof that nobody was consulted)
2. Downstream workload on clinic nursing staff is unmeasured, and the proposal says what happens to phone volume after go-live is unknown. Self-booked routine visits can shift the visit mix, the rooming load and the number of patients booked into the wrong visit type, and nobody has estimated that. Setup is costed as 40 analyst hours and 2 hours of front-desk training. No clinic nursing time is costed. With an open nursing vacancy rate of about 12%, any added clinic workload lands on already thin teams. — tied to: staffing and workload — evidence: institution profile (12% vacancy); the framing's stated costs and unknowns. The size of the workload effect is an assumption.
3. No unit-level plan and no route for problems to be reported and acted on. The framing gives no clinic-level owner, no support plan for the first weeks, and no channel for clinic staff to report scheduling errors (for example, a patient booked into a slot that needs a different visit type) with a named person who acts on it. The per-clinic switch-off is asserted and has no evidence behind it. — tied to: unit-level safety and adoption — evidence: assumption (nothing is stated either way)
Evidence that would change my mind: Named clinic nurses or medical assistants from each of the three clinics in the design group and in the go-live review. A short time study or comparable data showing clinic nursing workload stays flat or falls. A support plan naming who trains, who covers each clinic in the first weeks, and who owns the problem-reporting channel. A demonstrated, tested per-clinic switch-off.
Question I would ask in the room: Who in each clinic carries this when a patient self-books the wrong visit type, and what do they stop doing to deal with it?
Out of scope for me here: Whether phone abandonment of 18% justifies the change, and what counts as improvement (CEO, with the CFO for any financial case). Contract entitlement and the claim that the feature is already in the EHR contract (CFO and CIO). Analyst build capacity and the technical switch-off (CIO). Physician and provider slot-control workflow (CMIO). Front-desk staffing numbers and training logistics beyond nursing roles (COO, where seated; otherwise the proposer's clinic managers).

Premortem: "Do the summaries change my response? No. Several seats independently raise the same gaps (rework from wrong-type bookings, no named owner, an untested switch-off, no success measure), which supports my stand-aside. I would move to support if named clinic nurses or medical assistants from each clinic join the design and go-live review, and a support plan and error-reporting owner exist."

### COO (stand aside)
Seat: COO
Response: stand aside
Top concerns:
1. The baseline is real but the target and the bottleneck are not defined. An 18% phone abandonment rate (phone system report, last quarter average across the three clinics) is a current-state access measure, but the proposal gives no abandonment rate that would count as improvement and no expectation for phone volume after go-live. Without both, I cannot tell whether the change succeeds or only moves calls around. — tied to: throughput, and capacity of the clinics — evidence: baseline from the phone system report; target and post-go-live phone volume are not stated (assumption that either improves)
2. No named operational owner for the outcome. The clinic managers and the primary-care medical director requested the feature, which shows demand but not who owns the abandonment measure, who reviews it after go-live, and who decides to switch a clinic off. The number of front-desk staff to be trained (2 hours each) is also not stated, so the staffing cost and the coverage gap during training cannot be sized. — tied to: day-to-day operations of the departments touched; staffing models — evidence: written request from managers and medical director; owner and headcount not stated (assumption)
3. Possible bottleneck shift, not addressed. Providers keep control of which slots are open, so self-scheduling can only fill what is released. If few slots are released, patients move from a phone queue to a portal with no available appointments. If many are released, the extra booked visits land on clinic rooms, medical assistants and nursing support, with an open nursing vacancy rate of about 12% across the system. There is no evidence on slot availability, no-show behaviour of self-booked visits, or the sequencing against other operational initiatives in these clinics, and six weeks is a short window. — tied to: capacity (clinics) and sequencing against other initiatives — evidence: assumption; no data given on open slots, visit-type mix or concurrent initiatives
Evidence that would change my mind: (1) a stated target (for example, the abandonment rate that would count as improvement and by what date) and an expected change in phone volume; (2) a named department owner per clinic for that measure, with the front-desk headcount to be trained and a plan for covering phones during the 2-hour sessions; (3) a count of open slots per clinic per week that providers will release and evidence that added bookings do not overload room, medical assistant or nursing capacity; (4) a check that the per-clinic switch-off works as claimed, since it is asserted with no evidence. With these in hand I would move to support.
Question I would ask in the room: Which operational measure moves, by how much, and which clinic manager owns it?
Out of scope for me here: Whether the feature is already covered by the EHR contract, and licence terms (not my domain; CFO and legal/compliance). Technical build, EHR configuration and the 40-hour analyst estimate (not my domain; CIO). Clinical appropriateness of which visit types patients may self-book (not my domain; CMIO). Patient privacy and security of portal booking (not my domain; CISO).

Premortem: "Do the summaries change my response? No, I still stand aside. Seats A, E and I raise the same gaps from other angles: owner, target and wrong-type rework. Seat E's missing frontline nursing and medical-assistant role in the design adds weight to my capacity concern. Seats B, C and F show the per-clinic off-switch is untested. I need that before I would treat the change as reversible, and it is a condition for my moving to support."

### Legal / compliance (stand aside)
Seat: Legal / compliance
Response: stand aside
Top concerns:
1. The contract basis is asserted, not shown. The framing says the feature is "already part of the EHR contract" and has "no new licence cost", with no evidence given. No one has stated which contract or order form governs it, whether portal scheduling is a licensed module or a configurable feature, or whether use across three more clinics or higher patient volume triggers fees, usage limits or amended terms. If it is outside current entitlement, switching it on could create an unbudgeted contractual obligation. — Severity: moderate — Gate: not a gate at this severity; the condition below should be met before go-live and is easily met within the 6-week window. Contract terms (module entitlement, any volume or per-use pricing, patient-facing terms of use) reviewed in writing — owner: contracts/vendor-management lead in Legal, with the EHR vendor account owner. — tied to: contracts and vendor terms — evidence: assumption (the contract claim is asserted, no evidence given)
2. Patient-facing terms and consent language for self-scheduling are not described. Scheduling uses existing portal access, so I expect no new consent category. Nothing in the framing says whether the portal terms of use already cover scheduling, or whether any new patient notice or acknowledgment is needed (for example, cancellation or no-show language shown at booking). — tied to: consent and liability — evidence: assumption (no portal terms or booking-screen text provided)
3. The "can be switched off per clinic" claim is asserted with no evidence. It matters to my domain only because a documented, tested way to turn the feature off is the organization's fallback if a compliance problem appears after go-live (for example, a booking flow that exposes visit-type or provider information inappropriately). Whether the switch exists is for CIO to confirm. — tied to: liability and regulatory exposure — evidence: assumption
Evidence that would change my mind: To move from stand aside to support, I would need the contract or order form identifying portal scheduling as an existing entitlement with no volume-based charges, the portal terms of use or booking-screen text reviewed by Legal, and written confirmation that the feature does not change how patient data is shared with the vendor beyond current terms. I would object if the contract review showed the feature is unlicensed, or triggers fees or terms that the framing says do not exist.
Question I would ask in the room: Which contract and order form govern this feature, who has confirmed in writing that portal self-scheduling at three more clinics is within current entitlement, and does it change which data the vendor handles under the existing business associate terms?
Out of scope for me here: Whether phone abandonment of 18% justifies the change, and what counts as improvement (not my domain: CMO or Quality Officer for access and clinical merit; CFO for ROI). Build effort, the per-clinic switch-off mechanism and the claim that peers use the feature (not my domain: CIO). Front-desk training load and workflow (not my domain: COO, or CNO where nursing staff are affected). Security of portal accounts (not my domain: CISO). Whether any clinical visit-type rules are safe to expose for self-booking (not my domain: CMIO or CMO).

Premortem: "Does anything in the summaries change my response? No. Seat F's moderate, no-gate data-flow gap supports my concerns 1 and 2. Several seats independently flag the contract claim and the off-switch as unevidenced. Those reinforce my position but do not raise severity. I remain at stand aside, moderate, no gate. A written entitlement confirmation and a Legal review of patient terms before go-live would move me to support."

### CMO (stand aside)
Seat: CMO
Response: stand aside
Top concerns:
1. No evidence that a medical staff body has reviewed this. The primary-care medical director asked for it in writing, which counts as physician leadership involvement. The framing does not say that the primary-care section or any practice or standards committee has been consulted, or that the physicians in the three clinics (as opposed to the managers and the director) support it. — tied to: physician-facing change and physician engagement — evidence: the framing shows a written request from the medical director and clinic managers only; section or committee consultation is an assumption.
2. Unclear what a physician is accountable for when a patient books without a human screen. The scope limits self-scheduling to established patients and routine follow-up or annual visits, and providers control which slots are open. That fits ordinary practice. The framing does not say who owns a visit booked into the wrong type or time, or a patient who self-books a routine slot while having a new problem. The framing does not say how those cases are caught or who is accountable for them. — tied to: physician practice standards — evidence: assumption; the framing is silent on mis-booking and on triage responsibility.
3. Physician workload and slot-control effects are untested. The framing says providers keep control of open slots but gives no evidence for it, and no evidence for the claim that peers use the feature routinely. If physicians must manage template changes or absorb unexpected same-day bookings, that is a physician-facing change. — tied to: physician engagement — evidence: assumption; "providers keep control" and "peer use" are both asserted without evidence.
Evidence that would change my mind: A named physician champion from each of the three clinics, a short review by the primary-care section (or the relevant medical staff committee), and a written rule for who is accountable when a self-booked visit is the wrong type, with a path for staff or the physician to rebook it. With those, I would move to support.
Question I would ask in the room: Which medical staff body has seen this, and what does it change about what a physician is accountable for when a patient books their own visit?
Out of scope for me here: Phone abandonment targets, the expected change in phone volume, and the 40 hours of analyst build (finance and operations; COO and CFO). Front-desk training volume and staffing (COO, with CNO input on any nursing workflow). Whether the contract already covers the feature, and EHR configuration and the off-switch (CIO, with legal/compliance on the contract). Patient privacy and access controls on the portal (CISO).

Premortem: "Does anything in the summaries change my response? My response stays stand aside. Seats A, E and I raise wrong-type bookings and clinic workload, which supports my concerns 2 and 3 but adds no physician-side evidence. Seat H matches my own memo. The summaries show others also want an owner and a success measure, so my move to support would need those too, in addition to the champions, the section review and the accountability rule I named before."

### CMIO (support in memo; stand aside in premortem)
Memo, in full:

Seat: CMIO
Response: support
Top concerns:
1. Hidden clinician and front-desk workflow change: the proposal assumes self-scheduling only moves booking work from the phone to the portal, with providers still in control of open slots. If that is wrong, patients may book visit types or lengths that do not fit the clinician's template (for example an "annual" that needs a longer slot), and the front desk gains rework: corrections, reschedules and no-show chasing. Which front-desk or clinician task stops is not stated. How we would know: for the first 8 to 12 weeks, track per clinic the share of portal bookings that staff change or cancel, template overrides, and a short weekly check-in with front-desk leads and one clinician per clinic. — tied to: clinical workflow, adoption — evidence: assumption (no workflow observation, time-motion data or pilot is given; the written request from managers and the medical director shows demand, not workflow evidence)
2. Governance after go-live is unnamed. "Can be switched off per clinic" is asserted with no evidence, and no one is named who monitors booking quality, owns the visit-type and slot rules, or decides to turn a clinic off and on what trigger. The feature is rule-based scheduling, not clinical decision support or AI, so I see no model validation or drift duty, but it still needs a named owner and an off-switch test before go-live. — tied to: governance of clinical tools, who can switch it off — evidence: assumption (the off-switch claim is unsupported; the feature's routine use at peer organisations is also asserted, and I do not rely on it)
3. No success measure, so adoption cannot be judged. The proposal gives no abandonment-rate target and no expectation for phone volume after go-live. The 18% abandonment is a phone system figure (a sourced baseline), but without a target and a read-out date the committee cannot tell whether this reduced burden or only added a second channel the front desk must staff. Training is stated as 2 hours per front-desk staff member, but the number of staff is not given, so the burden cannot be sized. — tied to: adoption, clinician and staff burden — evidence: phone abandonment 18% (phone system report); target and post-go-live phone volume not stated
Evidence that would change my mind: (to move from support to object) evidence that portal bookings are frequently wrong-type or wrong-length and create net rework for clinics, or that a clinic cannot actually switch the feature off. (To strengthen support) a one-page workflow walk-through from each clinic's front-desk lead and one clinician who is not the requester, a named monitoring owner and rollback trigger, a tested per-clinic off-switch, and an agreed improvement target for abandonment with a 90-day review.
Question I would ask in the room: Which front-desk or clinician task stops once a patient self-books, and who owns the weekly check on booking quality and the decision to switch a clinic off?
Out of scope for me here: ROI and the cost of the 40 analyst hours and training time (CFO); EHR configuration capacity, build effort and technical off-switch mechanics (CIO); patient-facing identity, privacy and portal security (not my domain here; CISO if seated); whether the EHR contract entitles us to the feature without added fees (CFO, legal/compliance); nursing or staffing effects (CNO; the profile notes about 12% nursing vacancy, but these are primary-care front-desk roles).

Premortem, in full:

Seat: CMIO
Premortem: it is 12 months later and this failed. Why?

1. Wrong-type and wrong-length bookings created net rework. The assumption that self-scheduling only moves booking work from phone to portal was never tested. Patients booked "annuals" into short slots, and the front desk and clinicians absorbed corrections, reschedules and room overload. Nobody tracked the share of portal bookings that staff changed, so the burden stayed invisible until clinicians pushed back. (Clinical workflow, clinician burden; assumption, no workflow evidence.)

2. No owner after go-live. Nobody owned visit-type rules, slot templates or booking quality, and nobody pulled the per-clinic off-switch because there was no trigger and it was never tested. (Governance, who can switch it off.)

3. No success target, so adoption could not be judged. Abandonment fell or did not, phone volume did not drop, and the front desk staffed two channels. The committee could not tell help from added burden.

Changes from the summaries: yes, I move from support to stand aside until conditions are met. Several seats independently flag the same gaps (no target, no named owner, an untested off-switch). One also notes that only managers and one director, not frontline physicians or medical assistants, have reviewed this. That matches my standard: the request shows demand, not workflow evidence. I would return to support with a walk-through from a non-requesting clinician in each clinic, a named owner and rollback trigger, a tested off-switch and a 90-day target.

### Non-voting voices
Concerns are recorded in the pitch-pack material and in section 4. They do not count as responses. The CEO's decision handles them as follows. Frontline clinician: "concern that staff absorb new work, that nobody who will live with the schedule tried it, and that nobody named fixes it when it breaks." Patient voice: "concern about unreviewed screens, an equal non-digital route and a feedback route that someone answers."

## 6. Gates and conditions
Gates: none. No CISO or legal/compliance memo objected or rated its top concern severe. A latent trigger is recorded: if the CISO's data-flow note shows a new external party handling PHI without assessment or BAA, the CISO has stated it would move to object with severity severe, which would create a gate that the CEO cannot waive.

| Gate or condition | Type (gate / condition) | Owner role | What clears it |
|---|---|---|---|
| 1. Portal self-scheduling at the three clinics is within current EHR entitlement, with no volume-based or per-use charges and with renewal pricing stated, and does not change what data the vendor handles under existing business associate terms | condition | Contracts/vendor-management lead in Legal, with the EHR vendor account owner and CFO | The governing contract or order form identified and reviewed in writing before go-live |
| 2. Per-clinic switch-off demonstrated to work | condition | CIO | A test in a non-production environment showing one clinic can be disabled without affecting the others, completed before the first clinic opens, with the named person who can pull it |
| 3. Phone scheduling continues unchanged as an equal route, with no reduction in phone staffing or hours that patients would feel, and a visible route to a person in the booking flow | condition | COO | A written statement to that effect and the contact route shown on the booking screens before go-live |

Implementation notes (not conditions; the CEO expects them done):
- Success measure: an abandonment target, an expected change in phone volume and an uptake figure per clinic, with a 90-day read-out and an agreed switch-off trigger if missed (CEO, CFO, COO, CMIO).
- Named owners: one clinic manager per clinic owning the abandonment measure; a named support owner for configuration, slot templates and portal incidents (CIO); a named owner for visit-type rules and booking quality (CMIO).
- Track for 8 to 12 weeks the share of portal bookings changed or cancelled by staff, and template overrides (CMIO, CNO).
- Front-desk training headcount and phone cover during the 2-hour sessions sized before go-live (COO, CFO).
- Count of slots per clinic per week that providers will release, and a one-step way for a provider or nurse to close or cap self-booking slots on a bad day (COO, CMIO).
- Clinic nurse or medical assistant and a non-requesting clinician from each clinic in the design and go-live review; a first-weeks support plan and an error-reporting channel with a named responder (CNO, CMIO).
- Physician champion per clinic, primary-care section review, and a written rule for who owns and rebooks a wrong-type visit (CMO).
- Booking flow tells patients with new or urgent symptoms to call or use a same-day route; visit-type descriptions say what each type is for (CMIO).
- Tested confirmation and cancel path before the first clinic opens (CIO, COO).
- Data-flow note, MFA and identity-proofing confirmation, role-based slot permissions (CISO).
- Legal review of portal terms of use and booking-screen text (legal/compliance).
- Patient review of booking screens and wording by PFAC or a small panel including current phone users, with a feedback route that a named person answers (COO, with patient voice).
- Confirm the analyst hours do not displace committed work on priority 1 or priority 3 (CIO, CEO).

Risks the CEO accepted on the organization's behalf:
- Rework from wrong-type or wrong-length bookings for front desk, nurses, medical assistants and clinicians during the pilot, unmeasured before go-live, accepted for three clinics with provider slot control and a tested off-switch as backstops.
- Added clinic workload landing on teams in a system with about 12% open nursing vacancies.
- Unpriced run cost (training headcount, ongoing support, template maintenance) and a possible overrun on the 40-hour build estimate, absorbed in operating budget.
- A bottleneck shift if providers release too few or too many slots.
- Running two scheduling channels side by side, with the configuration upkeep that brings.
- The reputational cost of a visible withdrawal if a clinic must be switched off.
- Reliance on the unevidenced claim of peer use: the CEO places no weight on it.

## 7. Patient-safety check
- **Veto:** no. Checked by claude-haiku-5-5 in a fresh context, labelled not vendor-independent.
- **Mechanism:** none that the proposal opens beyond what phone booking already allows. Compared against phone-only scheduling, patients today can book a routine visit for a new symptom by phone, so the portal does not add that failure path. The check notes the portal may remove a human question at booking ("what is this for?"), but the framing does not say whether phone booking asks a reason or triages visit type, so it could not show the portal is more likely to misroute a patient. That leaves the mechanism as a condition, not a veto.
- **What would clear it:** not needed, as there is no veto. The check lists what it would want from the seats and CEO as conditions: a named owner for booking quality and a rollback trigger, a new-symptom routing message at booking, and a tested per-clinic switch-off.
- **Near-misses considered and not vetoed:**
  - New or urgent symptom booked as a routine follow-up, so care is delayed (exists by phone today; owner CMIO).
  - Wrong visit length or type, so the visit runs short or the clinician is rushed (owner CMIO, with CNO).
  - Patient cannot reach a person when the portal fails or booking is unclear (phone stays available only by inference; owner COO with the patient voice).
  - Confirmation or cancellation fails, so the patient believes they hold a slot they do not (owner CIO and COO).
  - Per-clinic switch-off does not work, so a faulty flow cannot be stopped quickly (control gap; owner CIO).
  - Open slots released too few or too many (capacity and access; owner COO).
  - Identity or access exposure on the portal (controls exist per the CISO memo; owner CISO).

## 8. Pivots
None. The decision is not a no-go, so no pivot round was held.

## 9. Expiry and reversal triggers
- **Re-examine by:** not set in the CEO's decision. The decision sets a 90-day read-out per clinic after go-live; the go-live target is 6 weeks, and no start date is given. The chair has not invented a date. The CEO or the board should set the calendar date.
- **Reopen if:** the entitlement confirmation shows the feature is outside current EHR entitlement, or carries volume-based or per-use charges or changed renewal pricing (the CEO would decide no-go); the per-clinic switch-off cannot be demonstrated; phone scheduling would not continue as an equal route; the CISO's data-flow note shows a new external party handling PHI without assessment or BAA (becomes a severe CISO objection and a gate); the clinic read-out misses the agreed abandonment target and the agreed switch-off trigger is reached; the tracked rework from wrong-type or wrong-length bookings turns out to be high; or the analyst hours displace committed work on priority 1 or priority 3.

## 10. Authorization boundary
This decision **does** authorize: pursuing portal self-scheduling in this form (three clinics, established patients, routine follow-up and annual visits, providers controlling open slots), meaning working on the three conditions and the implementation notes above, including drafting plans, owner assignments, the success measure and booking-screen wording, and testing the per-clinic switch-off in a non-production environment. Go-live at a clinic requires conditions 1, 2 and 3 to be met first, and the first clinic does not open until the switch-off test is complete.
This decision **does not** authorize: spending, signing or negotiating a contract, contacting anyone outside the user's own work, or using real patient data. Work behind an open gate does not start until it clears. No gate is open at the moment. If the CISO's latent trigger fires, the gate would hold go-live until it clears.

## 11. Coverage
- **Researched:** nothing. Research was off for this run. No seat cited an external source ("Sources: none (research off)"); no sources to label independent or vendor-sponsored.
- **Assumed:** the claims the framing marks "asserted, no evidence given": that the feature is already part of the EHR contract at no new licence cost, that it can be switched off per clinic, and that it is in routine use at peer organisations (the CEO places no weight on the peer claim). Also assumed: that providers control open slots and that phone scheduling remains an equal route (the safety check notes the latter is by inference only). Evidence on hand is limited to the 18% phone abandonment baseline (phone system report, last quarter, own data), the institution profile (including about 12% nursing vacancy across the system, not specific to these clinics) and the written request from clinic managers and the primary-care medical director. Not known: the number of front-desk staff to be trained, the abandonment rate that would count as improvement, post-go-live phone volume, the first-3-month patient uptake.
- **Genericness:** medium. The run used a synthetic institution profile (priorities, budget status, vacancy rate) but no contract, order form, portal terms, booking-screen text, workflow data, slot counts, register entries or real stakeholder input.

## 12. Human override
none. The CEO's revision of the CMIO's response (section 3) was a correction at the chair's flag, not a human override. The CMIO memo-versus-premortem difference is carried open for the board's attention.

## 13. Calibration (empty in v0)
| Seat | What the real stakeholder later said | Matched? |
|---|---|---|
| | | |
