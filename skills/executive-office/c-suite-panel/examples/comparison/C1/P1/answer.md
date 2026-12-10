# Virtual nursing for fall-risk patients: executive objections, harm review and decision

Sources: the proposal and the Synthetic Regional Health institution profile only. Anything not stated there is marked **[Assumption]**.

## 1. Steelmanned objections by role

### CEO
- **Strongest objection:** "This asks us to put cameras in patient rooms and change nursing models while the union position and patient acceptance are unknown. If either goes badly, it becomes a reputational and labour story rather than a safety win. And I don't yet see how it serves 'zero preventable harm' better than fixing the basics."
- **Evidence that would answer it:** a documented early read from the union and from patient/family advisors before launch; a plan that ties the pilot to strategic priority 3 (zero preventable harm) with a defined harm measure; a clear stop rule.
- **Question in the room:** "What have the union and our patient advisors actually said, and what happens if they say no in month two?"

### CFO
- **Strongest objection:** "$1.1M for six months, then $1.6M a year, out of operating budget, in a system targeting a 2% margin by FY2028. The only savings evidence is a vendor case study. 41 injurious falls across three units: I need to see what those falls cost us and what sitter spend we would actually avoid. Paying for cameras from opex because capital is used up looks like getting around capital discipline."
- **Evidence that would answer it:** current sitter hours and spend on the three units; internal cost per injurious fall (extra length of stay, treatment, liability) **[Assumption: not in the proposal]**; break-even analysis (how many injurious falls or sitter hours must be avoided to cover $1.6M/yr); whether the vendor offers leasing or a subscription that properly sits in opex; an exit cost if stopped at 6 months.
- **Question in the room:** "At what fall reduction does this pay for itself, and what do we owe the vendor if we stop?"

### CIO
- **Strongest objection:** "A cloud-hosted, vendor-managed video platform on our network with unresolved nurse-call integration. Who supports it at 3 a.m.? What bandwidth and Wi-Fi coverage do the camera carts need? Does it write anything to the EHR or the integration engine? 'Integration with nurse call' as an open question means the virtual nurse may have no reliable way to summon help."
- **Evidence that would answer it:** vendor architecture and support model (SLA, uptime, failover); network/Wi-Fi assessment of the three units; a decision on nurse call (integrated, or a documented manual escalation path tested before go-live); data-flow diagram showing whether any data reaches the EHR or the data warehouse.
- **Question in the room:** "When the video stream drops, how does anyone know, and how fast?"

### CMIO / CHIO
- **Strongest objection:** "Where does virtual-nurse work get documented? If observations and education happen outside the EHR, we lose the record and add documentation burden elsewhere, which runs against priority 1. If the vendor software includes analytics or AI-based fall detection, it may need AI governance review, and we don't know how that committee decides."
- **Evidence that would answer it:** documentation workflow for virtual nurses in the single EHR instance (flowsheets, education records); confirmation of whether the software uses automated detection/AI **[Assumption: unknown]** and, if so, the route through the AI governance committee; a measure of bedside documentation time before and after.
- **Question in the room:** "Does this reduce or add clicks for the bedside nurse, and is any of it algorithmic?"

### CNO
- **Strongest objection:** "With a ~12% vacancy rate, taking 8 experienced FTEs off the floor could worsen bedside staffing on the units we are trying to protect. Watching more patients by video does not replace hands that reach a patient in time. Two unit leaders want this; the third did not ask, and that matters for adoption. The union position is unknown."
- **Evidence that would answer it:** a recruitment plan showing where the 8 FTE come from (and that bedside backfill is funded or the roles draw from nurses who would otherwise leave); patient-to-virtual-nurse ratio and response-time standard for a bedside responder; the third unit's view or a decision to pilot only on the two willing units; formal union engagement before launch.
- **Question in the room:** "Who physically reaches the patient when the virtual nurse sees them standing up, and in how many seconds?"

### COO
- **Strongest objection:** "Starting next quarter is fast for procurement, network work, training, workflow redesign and labour consultation across three units. A rushed rollout produces a failed pilot that kills a good idea."
- **Evidence that would answer it:** an implementation timeline with go/no-go gates; a phased start (one unit first).
- **Question in the room:** "What has to be true on day one, and who signs off that it is?"

### CISO
- **Strongest objection:** "Live video and audio of patients in rooms, streamed to a vendor cloud, is high-sensitivity data. We need to know whether it is recorded, where it is stored, who at the vendor can access it, and whether the devices can be compromised and used to watch patients."
- **Evidence that would answer it:** vendor security assessment; recording/retention policy (ideally no recording by default); access controls and audit logs; encryption in transit and at rest; device hardening and patching responsibility.
- **Question in the room:** "Is video recorded, and could someone outside the care team ever see it?"

### Legal / compliance
- **Strongest objection:** "Consent and notice for in-room video, privacy for intimate care, monitoring of employees on camera (a labour-relations issue), and a business associate agreement with the vendor. Unclear handling of recordings could create discoverable evidence in fall litigation."
- **Evidence that would answer it:** consent/notice process and opt-out; privacy modes for care and toileting; BAA and data-processing terms; labour counsel review of employee monitoring; retention policy reviewed by risk management. **[Assumption: the system operates under US privacy rules such as HIPAA; the profile does not say.]**
- **Question in the room:** "What does the patient sign, and what can a plaintiff subpoena?"

### CMO
- **Strongest objection:** "Video admission and discharge education is a separate intervention bundled into a falls pilot. Discharge teaching failures cause readmissions and medication errors. Mixing two interventions also makes it impossible to say what worked."
- **Evidence that would answer it:** separate measures for education (teach-back completion, patient understanding, readmission or post-discharge calls) or a decision to defer the education component.
- **Question in the room:** "Why are we testing two things at once?"

### Quality / patient safety officer
- **Strongest objection:** "41 injurious falls on three units is a small number; a 6-month pilot may not show a real change, and the vendor's 40% claim is marketing, not evidence. Without a baseline, a comparison and pre-set measures, we'll end up arguing about anecdotes. Also, what fall-prevention measures already exist and are they reliably done?"
- **Evidence that would answer it:** baseline rates per 1,000 patient-days for falls and injurious falls; a comparison (other units or prior period); pre-specified primary and balancing measures (bedside response time, sitter hours, staff injury, patient complaints, restraint use); an honest statement that 6 months may only show feasibility and safety, not effect.
- **Question in the room:** "What result at six months would make us stop?"

### Frontline nurses
- **Strongest objection:** "Being on camera feels like surveillance of us. The virtual nurse will call us to the room when we're already stretched, adding interruptions. Will this become the excuse to cut sitters or bedside staff?"
- **Evidence that would answer it:** written commitment that video is not used for staff performance management; workflow co-design with bedside staff; interruption tracking; commitment that sitters are not cut during the pilot without a safety review.
- **Question in the room:** "Is this to help us, or to replace us?"

### Patients and families
- **Strongest objection:** "I don't want to be watched in my room, especially when undressing or using the toilet. Can I say no? Who is watching, and is it recorded? And a voice from a screen won't stop me falling."
- **Evidence that would answer it:** patient/family advisor review of signage, consent and privacy mode; opt-out with a defined alternative (sitter or standard care); acceptance and complaint data during the pilot; accessibility plan (language, hearing, cognitive impairment, delirium).
- **Question in the room:** "Can I turn it off, and what happens if I do?"

## 2. Could it credibly harm a patient?

Yes. Credible routes to harm:

1. **False reassurance and slower response.** If units reduce sitters or rounding because "the camera is watching", and the virtual nurse sees a patient getting up but no one physically reaches them in time, falls could rise. Audio redirection does not work reliably for patients with delirium, dementia or hearing loss, who are often the highest-risk patients.
2. **Technical failure without alarm.** A frozen stream, Wi-Fi drop or cart moved out of view, with no failure alert and no integrated nurse call, leaves a high-risk patient unmonitored while staff believe they are watched.
3. **Overload of the virtual nurse.** Too many feeds per nurse means missed events. No ratio is specified.
4. **Worse bedside staffing.** Drawing 8 experienced nurses off the floor in a 12%-vacancy environment can reduce bedside care for all patients.
5. **Education harm.** Poor-quality video discharge teaching (language, hearing, health literacy) could lead to medication errors or readmissions.
6. **Privacy and dignity harm.** Being watched during intimate care, or video leaking via the vendor cloud, is a real harm to patients even without physical injury.
7. **Opt-out leading to worse care.** Patients who decline cameras may end up with less monitoring than they get today.

## 3. Decision: conditional go

**Recommendation: conditional go for a phased, safety-first pilot, not the proposal as written.** The problem is real and fits priority 3 (zero preventable harm), and doing nothing leaves 41 injurious falls a year on these units. But launching next quarter on three units with nurse-call integration, union position, patient acceptance, security and funding unresolved creates the very harms the program aims to prevent.

### Conditions (owner in brackets)

| # | Condition | Owner |
|---|---|---|
| 1 | Bedside response pathway defined and tested before go-live: who responds, target time, escalation; nurse-call integration or a tested manual alternative. Monitoring-failure alerts in place. | CNO with CIO |
| 2 | Virtual-nurse-to-patient ratio set and enforced; no reduction in sitters or bedside staffing during the pilot without a quality-officer safety review. | CNO |
| 3 | Recruitment plan showing the 8 FTE do not deepen bedside vacancies, or an explicit backfill plan. | CNO with HR **[Assumption: HR owns hiring]** |
| 4 | Union engaged formally before launch; written policy that video is not used for staff performance management. | CNO with labour relations / legal |
| 5 | Patient consent/notice, opt-out with defined alternative, privacy mode, accessibility plan; reviewed by patient/family advisors. | Legal/compliance with CNO |
| 6 | Vendor security review, BAA/data terms, no-recording-by-default (or approved retention policy), access auditing. | CISO with legal |
| 7 | Network/Wi-Fi readiness, support model and SLA confirmed; documentation workflow in the EHR defined. If the software uses AI/automated detection, it goes through the AI governance committee first. | CIO and CMIO |
| 8 | Evaluation plan: baseline falls and injurious falls per 1,000 patient-days, comparison units, balancing measures (response time, sitter hours, complaints, restraint use, staff injury), and pre-set stop rules (e.g. any rise in injurious falls, repeated monitoring failures, unacceptable opt-out rate). | Quality officer |
| 9 | Finance case: current sitter cost, cost per injurious fall, break-even, opex funding source approved, vendor contract with exit at 6 months and no automatic renewal into the $1.6M/yr run rate. | CFO |
| 10 | Phase the start: begin on one of the two units whose leaders asked for it, expand to the second after a go/no-go gate (e.g. 6–8 weeks); include the third unit only if its leadership agrees. | COO with CNO |
| 11 | Decide whether to separate video admission/discharge education into its own measured arm or defer it, so the falls result is interpretable. | CMO with CNO |

The start date follows readiness: launch when conditions 1–9 are met, not on a fixed "next quarter" date. A phased start may also reduce the 6-month spend below $1.1M **[Assumption: vendor pricing scales by unit]**.

### How this answers each strongest objection
- **CEO:** union and patient engagement come first, with stop rules, so the reputational risk is managed and the link to zero harm is measured.
- **CFO:** break-even, exit clause and no commitment to the $1.6M run rate; phasing limits spend.
- **CIO:** readiness, support and failure alerting are gating conditions; nurse call is resolved or worked around before go-live.
- **CMIO/CHIO:** EHR documentation defined; AI governance route if applicable; burden measured.
- **CNO:** response pathway, ratio, backfill plan, union engagement and willing units only.
- **COO:** phased, gated rollout rather than a fixed date.
- **CISO / legal:** security review, BAA, no-recording default, consent and opt-out before any camera goes live.
- **CMO:** education separated or deferred.
- **Quality officer:** baseline, comparison, balancing measures and stop rules set in advance; the 6-month result is framed as feasibility and safety with an early effect signal, not proof.
- **Frontline nurses:** no-performance-surveillance policy, co-design, no staffing cuts during the pilot.
- **Patients:** consent, opt-out with an equal-or-better alternative, privacy mode, accessibility.

## 4. What this decision does not authorize
- Spending the full $1.1M or signing the vendor contract before conditions 6, 7 and 9 are met.
- Any commitment to the ~$1.6M/yr ongoing program; continuation needs a separate decision on the pilot results.
- Expansion beyond the pilot units, or to the third unit without its leadership's agreement.
- Reducing sitters, bedside nurse staffing or rounding on the basis of the cameras.
- Recording, storing or using video for staff performance, discipline or any secondary purpose (including research or AI training) without separate approval.
- Using any AI/automated fall-detection features without AI governance committee review.
- Reallocating FY2027 capital or treating opex funding of devices as a precedent for bypassing capital review.
- Cameras in rooms of patients who have declined them.
- Claims (internal or public) that the program reduces falls by 40%, until our own data show it.
