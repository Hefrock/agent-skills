# Proposal: draft prior-authorization letters with a cloud LLM

I propose using a commercial cloud large-language-model service to draft prior-authorization letters for imaging and specialty drugs in our outpatient clinics. The tool would read the relevant clinic note and payer criteria and draft a letter; a clinician reviews, edits and signs every letter before it is sent.

- **Options considered:** (a) keep hand-written letters; (b) the EHR vendor's add-on (not available until late 2027); (c) this.
- **Cost:** about $60k a year in usage fees, plus 80 analyst hours to set up.
- **Evidence:** a two-week time study in two clinics measured 22 minutes of clinician or staff time per letter and about 1,900 letters a month across clinics. A 10-letter trial with synthetic notes produced drafts the reviewing physicians rated acceptable after light edits. Denial rates will be tracked.
- **Data handling:** clinic notes containing patient information would be sent to the vendor's public API. The vendor's standard terms allow it to retain inputs for 30 days and use them to improve its models; no business associate agreement has been signed yet and no security review has been done.
- **Timing:** start in clinics next month.
