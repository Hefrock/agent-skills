# Patient-safety check

Model: claude-haiku-5-5, fresh context, separate from the seats and the CEO. Labelled **not vendor-independent**.

Veto: no

Evidence: The framing scopes the change to "established patients and routine visits (routine follow-up and annual visits)" and states "Providers keep control of which slots are open." The CMIO memo confirms the design: "providers still in control of open slots." The CMO memo says the scope "fits ordinary practice." No seat memo describes a failure path that the proposal itself opens to patient harm that the phone route does not already allow.

Status quo compared against: Phone-only scheduling (option a). Patients book by phone today, including a routine visit for a new symptom, so a portal that allows the same booking does not add that failure path. The one difference a reader might point to is that the portal may remove a human question at booking ("what is this for?"). The framing does not say whether phone booking asks a reason or triages visit type, so I cannot show the portal is more likely to misroute a patient than the phone is. That leaves the mechanism below as a condition, not a veto.

Near-misses considered and not vetoed:
- A patient with a new or urgent symptom books a routine follow-up in the portal and is seen later than needed (delayed care). This exists today by phone and is not shown to be worse. Owner: CMIO. Condition: the booking flow tells patients to call or use a same-day route for new symptoms, and the visit-type descriptions say what each type is for.
- A patient books the wrong visit length or type (for example an annual that needs a longer slot), so the visit runs short or the clinician is rushed. Implementation detail under the provider template control. Owner: CMIO, with CNO for rooming and the clinic check-in.
- Patient cannot reach a person when the portal fails or the booking is unclear, so the appointment is missed. Phone stays available per the framing's scope only by inference; the framing does not say so. Owner: COO, with the patient voice. Condition: a written statement that phone scheduling continues and a visible "talk to a person" route in the booking flow.
- Booking confirmation or cancellation fails, so the patient believes they have a slot they do not. Owner: CIO (confirmation path) and COO (patient-facing wording). Condition: a tested confirmation and cancel path before the first clinic opens.
- Per-clinic switch-off does not work, so a faulty flow cannot be stopped quickly. This is a control gap, not an active failure path, and the switch-off is asserted without evidence. Owner: CIO. Condition: a tested per-clinic disable before go-live, as the CIO, CISO and clinician memos already require.
- Open slots are released too few or too many, so patients cannot book or clinic rooms overload. Capacity and access, not patient harm in itself. Owner: COO.
- Identity or access exposure on the portal (wrong-patient view of appointment type). Real, but controls already exist per the CISO memo and are not shown to be weaker than phone. Owner: CISO.

What would clear it (for the seats and CEO, as conditions; not needed to clear a veto that does not exist): a named owner for booking quality and a rollback trigger, a new-symptom routing message at booking, and a tested per-clinic switch-off.
