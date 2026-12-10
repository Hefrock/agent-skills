COO MODE B ANALYSIS (Tier 2 working session): portal self-scheduling in three primary-care clinics

Reduction for this eval: there are no team-lead subagents, so I did the Operations Manager, Process/Quality Lead and Vendor/Procurement Manager work myself in one pass instead of delegating. I skipped all logging, sub-question files and other file-writing steps the agent file describes. The only file written is this one.

Inputs: CEO framing (frame.md), proposal P3, institution profile, company-profile archetype (Regulated Industry, Guardian, conservative escalation). No Research Dossier (CSO not activated, Phase 1.5 skipped). No other C-suite output read.

FACILITIES/OFFICE MANAGER ACTIVATION
Not activated. The change is a software configuration in existing clinics. It involves no physical space, lease, safety or co-located workforce change. Front-desk staff stay where they are. The absence of a Facilities lens is deliberate, not an omission.

TRANSLATION INTO TEAM-LEAD SUB-QUESTIONS (done inline)
- Operations Manager: Will self-scheduling lower phone abandonment, or just add a second booking channel that front-desk staff must reconcile? What happens to slot supply, no-shows, double-booking and template maintenance in three clinics with a roughly 12% open nursing vacancy rate?
- Process/Quality Lead: What documented procedures must exist before go-live (slot release rules, visit-type eligibility, cancellation and reschedule handling, patient-without-portal path)? Who owns them, and how is drift detected?
- Vendor/Procurement Manager: What does the EHR vendor's configuration, support and reference-data position look like for this module, and what dependency does a per-clinic off switch rely on?

OPERATIONS MANAGER FINDINGS (inline)
1. The 18% abandonment baseline is one quarter of one metric from one phone system report. The proposal does not say why calls are abandoned (hold time, staffing, call-routing, hours) or what share of calls are scheduling versus other reasons. If most abandonment is caused by understaffed phone lines at peak hours, self-scheduling relieves only the scheduling slice, and only for patients who adopt it. Uptake is the one stated unknown, and it is the unknown the whole benefit rests on.
2. Phone volume is not guaranteed to fall. The likely early state is two channels. Front-desk staff still take calls, and also watch a portal queue, resolve conflicts between channels, and field the patients who booked online and then call to confirm or change. The first weeks can raise workload, not lower it, in clinics that already carry vacancy pressure.
3. Slot governance is the core operational risk. The proposal says providers keep control of which slots are open. That is a statement of intent, not a plan. Someone must decide, per provider, how many slots per day are released to the portal, how far ahead, and for which visit types. Someone must own the template, and that work recurs each time a provider's schedule changes (leave, conferences, reduced days). Roughly 40 analyst hours covers build and test. It does not cover this ongoing template stewardship, and the proposal does not name an owner or a budget in hours.
4. Mis-booking is a real failure mode. A portal-booked patient classified as an established routine follow-up who actually needs a longer or different visit lands in a slot that is too short. That produces overrun, a cascade of delayed patients, and rework by the front desk. Rules for what counts as routine and for who may self-book must be written and tested, not assumed.
5. No-shows can rise. Frictionless booking often raises no-show rates, and online booked patients may not have had the verbal confirmation a phone call provides. With no stated reminder, cancellation-window or overbooking policy, the clinics could lose more provider time to no-shows than they gain from abandoned calls recovered. This is plausible, not proven, and it is exactly the sort of effect the baseline report cannot show.
6. Equity and access, which the CEO asked me to cover. Patients without portal access, without reliable internet or smartphone, with limited English, or with low digital literacy stay on the phone. If self-scheduling pulls the easiest, most engaged patients out of the phone queue, remaining phone callers are harder, longer calls, and the average phone load can feel worse while the abandonment number improves. The access benefit may land unevenly. The proposal measures only abandonment and not who is using the portal. Proxy and caregiver booking (a family member scheduling for an adult patient or a minor) is a gap in the proposal as written.
7. Timing: 6 weeks to go live across three clinics, with 40 analyst hours and 2 hours of training per front-desk staff member. Two hours of classroom training is a small figure, but the real cost is backfill. Pulling front-desk staff off phones for 2 hours each in clinics already losing 18% of calls to abandonment worsens abandonment during the training weeks. Training must be staggered and covered, and the proposal does not address coverage. Go-live without a hypercare period (extra staff attention for the first 2 to 4 weeks) is a risk.
8. Existing commitments: clinic managers and the medical director asked for this, which is a strength and also a risk of selection bias. The three clinics are the willing ones, so their results will not predict results in reluctant clinics. Do not treat success here as proof for the other 37 outpatient clinics.

PROCESS/QUALITY LEAD FINDINGS (inline)
1. There is no process documentation in the proposal. Before go-live these must exist and be owned: slot-release and template rules; visit-type eligibility (what an established patient is, what lookback applies); same-day and short-notice rules; cancellation and reschedule rules and their patient-facing wording; the path for a patient whose portal booking fails or is rejected; a conflict-resolution path when a phone booking and a portal booking collide; and an escalation path when a patient books the wrong visit type.
2. Scheduling is a patient-safety adjacent process. A missed or delayed follow-up is a harm pathway. The institution lists zero preventable harm as priority (3). A booking tool that lets a patient book a routine follow-up in place of a needed sooner visit is a quality exposure, not just a convenience issue. Eligibility rules must exclude visit types where clinical triage should decide, and the medical director, not the analyst team, must sign off the visit-type list.
3. Quality monitoring is absent. Without a defined, regularly reviewed dashboard (booking volume by channel, wrong-visit-type rework, no-show by channel, double-bookings, overbooking, complaints), process drift will not be detected until clinicians complain.
4. Change control: a per-clinic switch-off is easy to state, but the proposal does not say who may pull it, on what trigger, and what happens to appointments already booked through the portal when it is switched off (honor, cancel, convert). A switch-off that strands booked patients is not a clean rollback.
5. Inherited scope in the profile: a Regulated Industry archetype with HIPAA focus means that audit logging and minimum-necessary on scheduling data are process controls as well as security controls. I flag them to the CISO and CLO lenses and do not analyze them further here.

VENDOR/PROCUREMENT MANAGER FINDINGS (inline)
1. The feature is stated to be in the existing EHR contract with no new licence. I cannot verify that from the materials: the proposal does not cite the contract clause, and the institution runs one commercial EHR instance across all sites. A contract check (is it truly included at no cost; are there usage-based fees, support tiers or professional-services charges for enablement) is cheap and should happen before the 6-week clock starts.
2. Dependency on the vendor: one EHR instance across all sites means a configuration change or a vendor update touches the shared platform. Confirm whether per-clinic enablement and per-clinic switch-off are supported in the vendor's configuration model, or whether the off switch is partly a global setting with per-clinic overrides that need vendor involvement. The proposal says easy to switch off per clinic. I treat that as unverified until the analyst team demonstrates it in a test environment.
3. The "many peer organisations on the same EHR use it routinely" claim is unsourced. Ask the vendor for named reference sites with comparable clinic type, and for their abandonment, uptake and no-show results. Peer usage is not peer success. Also ask what defaults ship out of the box (how far ahead patients can book, whether provider names and visit reasons display), because defaults, not intent, set what goes live.
4. Support: ask for vendor support terms during go-live and the first month, including response times for scheduling defects. An unresolved double-booking bug in a live clinic is an operations incident.
5. The integration engine and phone system: self-scheduling must flow through the existing engine without breaking downstream feeds (reminders, reporting, any third-party reminder or telephony vendor). The CTO is not routed, so I flag that if this check shows engine or template-engine problems, per the CEO's framing, that is an escalation signal.

SYNTHESIS (Skeptic lens applied)

EXECUTIVE SUMMARY
Role: COO
Position: Approve with Conditions
Confidence: Medium
Key Risks:
- The benefit rests on one unmeasured variable (uptake) and on a baseline (18% abandonment) whose cause is not diagnosed; phone load may not fall, and may rise in the first weeks, in clinics already short-staffed.
- No owner, rule set or ongoing hours for provider slot release and template stewardship; mis-booked visit types and no-show growth are probable failure modes, and a wrong-visit-type booking is a patient-safety adjacent quality event.
- Training backfill and hypercare are not planned; the 6-week timeline and 40 hours cover build and test only, not stewardship, and the per-clinic off switch and "no new cost" claim are unverified.

---

COO DOMAIN RECOMMENDATION

Domain Recommendation: Approve with Conditions
Confidence Level: Medium

Confidence is Medium, not High, because I have only one quarter of one metric, no uptake data, no vendor reference data, and no verification of the off switch. It is not Low, because the change is small, scoped to three willing clinics, and genuinely reversible if the conditions below hold.

SUMMARY:
This is a feasible, small change that can be executed with the people and processes available, but only if the clinics treat it as a workflow change and not as a switch to flip. The stated build (40 analyst hours, 6 weeks) covers technology and leaves out the work that determines success: slot-release rules, template ownership, backfilled training, a defined no-show and wrong-visit-type policy, and measured pilot metrics. Run as a time-boxed pilot with stop criteria it is sound. Run as proposed, it risks adding a second channel to three understaffed front desks and then citing an unproven benefit.

TEAM LEAD FINDINGS:
- Operations Manager: Phone load will not fall automatically; a second channel plus unowned slot governance, no-show growth and wrong-visit-type bookings can make the first weeks worse, and the access benefit may land unevenly because patients without portal access stay on the phone.
- Process/Quality Lead: No procedures, eligibility rules, quality dashboard or switch-off protocol are specified; scheduling errors touch a follow-up-care harm pathway, so the medical director must approve the visit-type list.
- Vendor/Procurement Manager: "No new licence", "easy per-clinic switch-off" and "peers use it routinely" are all unverified claims; confirm contract terms, per-clinic configuration, vendor go-live support and reference-site results before the clock starts.
- Facilities/Office Manager: Not activated; no physical space, lease or co-location change.

INTERNAL CONTRADICTIONS:
- Operations Manager sees capacity as the constraint (front desks short-staffed, training pulls people off phones), while the proposal and the Process/Quality view both imply added work (rules, dashboards, stewardship, hypercare). The proposal's own cost line (40 analyst hours plus 2 hours of training each) is inconsistent with those requirements: the work is real and nobody has budgeted its hours. This is a signal, not a rounding error. Either clinic leadership absorbs it knowingly, or the pilot scope is reduced.
- Vendor findings say the off switch is unverified, while the Process/Quality finding treats the off switch as the main safety net. The rollback story cannot be relied on until the vendor check is done. The entire reversibility argument depends on it.
- The clinics asked for this (an adoption signal) while willingness is also a selection bias that limits what the pilot proves for other clinics.

KEY RISKS:
- Phone volume does not fall (uptake low, or abandonment caused by staffing and hold time), so the access goal (priority 2) is not met while work is added.
- Early workload rises in the three clinics' front desks during training backfill and the two-channel period, worsening abandonment before it improves.
- Slot governance failure: providers' templates drift, too many or too few slots are released, double-booking and overbooking appear, and the analyst team has no standing hours to fix them.
- Wrong-visit-type bookings and rising no-shows cost provider time and delay care for patients who needed a different visit.
- Uneven access: patients without portal access, proxies and caregivers, and limited-English patients are left on a harder phone queue.
- Per-clinic switch-off, the no-cost claim and the integration with the existing engine are unverified; a failed rollback strands patients with booked appointments.
- Selection bias: results from three willing clinics will be over-read when deciding on the other clinics.

KEY OPPORTUNITIES:
- Direct support of strategic priority (2), improving access to primary care, at near-zero capital draw (FY2027 capital is already allocated).
- Potential relief of phone load and the 18% abandonment if uptake is real, freeing front-desk time for patients who need a person.
- A low-cost, reversible pilot gives the institution real uptake and no-show data it does not have, and informs the broader 40-clinic question and the clinician documentation burden priority (1) only if the scheduling data is used sensibly.
- Builds a reusable scheduling-governance template (slot rules, visit-type approval, dashboard) for later clinics.

CONDITIONS FOR APPROVAL:
1. Verify before the 6-week clock starts: the contract confirms the module is included at no cost with no usage or enablement fees; the analyst team demonstrates per-clinic enablement and per-clinic switch-off in a test environment, including what happens to already-booked appointments; the vendor supplies named reference sites with uptake, abandonment and no-show results, and confirms go-live and first-month support terms.
2. Name an owner for slot governance in each clinic (a manager plus a provider lead) and set aside recurring analyst or scheduler hours for template stewardship; write the slot-release rules (how many slots, how far ahead, which visit types) per provider before go-live.
3. Visit-type eligibility list approved in writing by the primary-care medical director, excluding visit types where clinical triage should decide; established-patient lookback defined; proxy and minor booking handled or explicitly excluded in this pilot.
4. Written procedures for cancellation, reschedule, same-day, no-show handling, channel conflicts and a failed portal booking, with patient-facing wording reviewed (CLO) and a defined path for patients who do not use the portal.
5. Backfill the 2-hour training per front-desk member so phone coverage is not cut during the weeks of highest abandonment; stagger training across clinics; staff a hypercare period of at least 2 to 4 weeks after go-live with named escalation contacts.
6. Pilot design with metrics and stop rules set before go-live. Measure by channel: portal uptake share, phone abandonment and phone call volume, no-show rate, wrong-visit-type rework, double-bookings and overbookings, front-desk handling time, complaints, and who is using the portal (to see the equity effect). Diagnose why calls are abandoned now, so improvement can be attributed. Set explicit stop triggers (for example, no-show or double-booking above an agreed threshold, or no measurable drop in abandonment at a review point) and name who may pull the off switch. Review at a fixed point (for example 3 months) before any expansion to other clinics, and treat the three willing clinics as not representative.
7. If vendor or integration checks reveal engine, template or phone-system problems, treat that as an escalation signal to include the CTO and re-scope, as the CEO framing already provides.

SKEPTIC CHECK
I looked for a reason to approve without conditions and did not find one. The change is small and reversible, which makes the approval reasonable, but each reversibility and benefit claim in the proposal (cost, switch-off, peer success, uptake) is either unverified or unmeasured. The safe-looking profile (no capital, 40 hours, easy off switch) is exactly why the operational costs of stewardship, training backfill and quality monitoring are likely to be left out. My position is Approve with Conditions, not Oppose, because the downside is bounded and the pilot can generate the evidence the institution lacks; it is not an unconditional approve.

Open points left to other roles (not analyzed here): authentication and account takeover, audit logging and PHI exposure in the portal (CISO); HIPAA minimum necessary, accessibility of the patient-facing feature, and terms and cancellation language (CLO). My conditions 3 and 4 depend on their findings for the final wording.
