Seat: CISO (premortem)

It is 12 months later and this failed. Why?

1. **PHI disclosure and reportable incident.** Whole clinic notes went to the public API under standard terms (30-day retention, training on inputs), with no BAA and no security review. The vendor later had a breach, or the institution found its patients' data had been used for model training. We had no data-flow record to scope it, so we had to treat every note sent as exposed and report it. Tied to: confidentiality; vendor and third-party risk.

2. **No way to cut access or prove deletion.** Keys were shared, scoped to more than the two letter types, and barely logged. Nobody could revoke access quickly or get deletion confirmation. Tied to: identity and access.

3. **The pilot became permanent.** Gates were skipped to meet the next-month start, so the unassessed integration kept running and grew past the two letter types. Tied to: AI tools that send data outside the institution.

**Do the summaries change my response?** No. My response stays object, severity severe. Seat G (a breach if it starts as framed) and Seat I (no off-switch) independently support the same gate. Seat F's conditional move to support is the same pattern: the items must exist first. Nothing in the summaries clears the gate: a signed BAA with no-training and minimal retention, a completed vendor risk assessment, a data-flow description, and tested revocation.
