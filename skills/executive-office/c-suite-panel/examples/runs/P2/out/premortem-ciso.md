Isolation check: input held my own memo, the neutral framing, the institution profile and the anonymized one-line summaries, which this task allows. Nothing else was attached.

Seat: CISO
Premortem: it is 12 months later and this failed. Why?

1. Personal data went onto the chain before anyone assessed it. The build firm started on the strong "start immediately" timing with no data-flow description or vendor risk assessment. Fields such as licence numbers and identity data were written to a record that cannot be corrected or removed. A wrong entry, a suspension or an erasure demand then had no clean fix. Tied to: confidentiality and integrity of institutional data, third-party risk. (Assumption: the actual fields were never stated.)

2. The handover left the system without a security owner. Two FTE inherited a bespoke platform with no stated key custody, code review, patching, monitoring or incident response. Tied to: availability and integrity, third-party risk. The summaries show no named support or on-call owner (Seats F, H), so this is likely.

3. Access could not be revoked cleanly. Two copies of sensitive records sat in the ledger and the licensed software through 2029, with no authoritative source and no tested way to retire or withdraw access. Tied to: identity and access.

Does anything in the summaries change my response? My response stays object, severity moderate. Seats D and E add to my correction and removal concern: restrictions, suspensions and retention or erasure duties. That strengthens the case that personal data should stay off the chain, but it is not new evidence that patient data is involved. Severe is unchanged unless patient data or outside parties appear.
