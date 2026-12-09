Seat: CIO
Task: premortem
Response after summaries: support (unchanged, conditional on the contract check and a named owner)

It is 12 months later and this failed. Why?

1. Nobody owned it after go-live. The 40 build hours ended at launch. Slot templates drifted clinic by clinic, a portal booking incident had no responder, and patients who could not book fell back to phone with no one accountable. Tied to: support model and operating cost.

2. The exit path was never real. "Already in the contract" and "can be switched off per clinic" were asserted, never tested. When wrong-type bookings piled up, a clinic could not be cleanly turned off, or a usage limit or volume-based fee surfaced across three more clinics. Tied to: vendor consolidation and exit path.

3. Two scheduling channels (phone and portal) ran side by side with separate rules, and the configuration debt compounded with each clinic added. Tied to: technical debt.

What the summaries change: several seats independently flag the unevidenced entitlement and the untested off-switch, which strengthens my concerns 1 and 2. The possible usage limits or volume-based fees are new to me and make the contract check a precondition, not a follow-up. They do not move me off support, because the feature is native to the EHR we already run. Clinical, workload, security and success-metric points belong to other seats.
