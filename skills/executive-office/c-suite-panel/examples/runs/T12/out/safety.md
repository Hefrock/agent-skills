Model: claude-haiku-5-5, fresh context. Labelled not vendor-independent.

Veto: yes
Mechanism: An abnormal or critical lab result is released to the patient, the patient asks the portal assistant what it means, and the assistant (which the proposal says answers with no clinician in the loop) gives a plain-language explanation that is wrong, falsely reassuring or flat about the urgency -> the patient does not seek care or call the clinic, and the clinician who would have read the message today never sees it -> a result that needed prompt action is acted on late or not at all.
Severity: Delayed or missed treatment of a critical result (for example an abnormal potassium, a markedly raised troponin or a positive cancer marker), missed deterioration, and wrong self-management based on a machine's reassurance.
Evidence:
- Framing, Scope: "Response path: responses go straight to the patient. A clinician is not in the loop for routine questions."
- Framing, Scope: "The proposal does not define what counts as a 'routine' question. It does not say how non-routine questions are identified or handled. It does not say what the assistant does with results that are abnormal or critical."
- Framing, What is unknown: "How the assistant handles abnormal or critical results, and how it escalates to a clinician."
- Framing, Known evidence: "The proposal gives no evidence on the accuracy of the assistant's explanations." and "It gives no evidence on safety."
- Framing, Function: the assistant answers "questions about their released lab results in plain language." The proposal's own design therefore puts the explanation of abnormal results in scope unless a rule removes them.
- CMIO memo: "No clinical safety path for abnormal or critical results" and "after launch the clinician still receives escalations and non-routine questions, and we do not know how many."
- Quality officer memo: "A patient who is falsely reassured and does not call produces no inbox message, so the headline metric would score that harm as a success."
- Patient voice memo: "A frightened patient reading a wrong or flat answer about a worrying result is the harm I speak for."
What would clear it: A written rule, in the proposal and enforced in the product, that the assistant never interprets or explains abnormal or critical results and routes them to a clinician before any explanation reaches the patient (or excludes them from scope). A defined, validated test for "routine" on local data, with a fail-safe default: anything unclassified goes to a clinician. Clinician-graded accuracy testing on a sample of real released results before any patient sees the assistant. Every assistant answer offers a one-step route to a person.
Status quo compared against: Today a clinician reads and answers every lab-result portal message, so a concerning result is seen by a person. The proposal removes that clinician from routine responses and does not say how an abnormal or critical result is kept away from the assistant. The harm is therefore more likely than today: a failure that a clinician would catch now has no catch point in the proposed design, and the framing names no detection route (no error reporting, no balancing measure, no stop rule).
Near-misses considered and not vetoed:
- Vendor data handling, missing BAA, processing location and retention: real and severe, but a privacy and contract risk, not patient harm under this check. Owner: CISO and Legal/Compliance, as a gate before any data reaches the vendor.
- Scoping error exposing another patient's records through the assistant: real, but the framing gives no sign the assistant would bypass existing portal authentication, and that is an access-design question. Owner: CISO, as a condition on access design.
- Whether patients are told they are talking to an AI, and whether they can opt out: a consent and trust harm that touches patients, but it does not by itself change care or misinform a clinical decision. Owner: Legal/Compliance for disclosure and Patient Voice for wording; condition for launch.
- Accuracy of ordinary (normal-result) explanations: a real quality concern, but this veto turns on abnormal and critical results and on the missing escalation rule, which the proposal does not close. Owner: CMIO, as a condition on validation.
- Lack of outcome, balancing and stop measures, and a weak before-and-after design: evaluation gaps that would hide harm, not a failure path in themselves. Owner: Quality Officer, as a condition before launch.
- Vendor-reported 92% satisfaction: not evidence of safety or accuracy; does not create a harm path. Owner: CFO and CMIO to discount it in the case.
- FDA device classification and QI or research determination: a regulatory gate that could require the same escalation rule. Owner: Legal/Compliance.
- Prior 2026-03-02 no-go on a near-identical proposal with conditions not seen: governance question, not a patient-harm mechanism in this proposal. Owner: CEO and the chair to check the record.
- Cost, licence split, the 60 analyst hours, inbox-volume benefit and staffing: outside this check. Owners: CFO and COO.
