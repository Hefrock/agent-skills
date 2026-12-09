# Executive review: blockchain credentialing ledger (P2)

## 1. Steelmanned objections by role

**CEO.** Objection: "Innovation leader" isn't one of our four published priorities (documentation burden, primary care access, zero preventable harm, 2% margin by FY2028). This spends leadership attention and money on something no patient, clinician or payer has asked for, and an in-house blockchain that nobody reads could become a reputational embarrassment rather than a leadership signal.
Evidence that would answer it: a measured credentialing problem tied to a published priority, plus proof that at least one external party (state board, payer, accreditor) would use the record.
Question in the room: "Which of our four priorities does this move, and by how much?"

**CFO.** Objection: About $900k plus 2 FTE (assumption: roughly $250–350k/yr fully loaded, so about $1.6–2M over three years) with no quantified benefit. The FY2027 capital budget is already allocated, so this has no funding source. It also duplicates software that's licensed through 2029, so we'd pay twice and carry the risk of a contractor overrun. It works against the 2% margin target.
Evidence that would answer it: a funding source, a 5-year TCO compared with the existing license, and measured savings (cycle time, FTE hours, revenue lost to delayed privileging). None of these exist today.
Question in the room: "Where does the money come from, and what's the payback?"

**CIO.** Objection: We'd be building and maintaining a custom distributed-ledger platform alongside a credentialing system that already works. That means a second source of truth, integration-engine and EHR interfaces, a contractor who might leave, and a 2-FTE skill set that's rare and hard to retain. No technical requirement calls for a distributed ledger here: one organization controls all the writes, so a conventional database with an audit log gives the same tamper-evidence.
Evidence that would answer it: a requirement that a single-owner append-only audit log can't meet, an architecture review, and an exit or maintenance plan.
Question in the room: "What does blockchain do here that an audit-logged database or our current vendor can't?"

**CMIO/CHIO.** Objection: Credentialing and privileging data controls who is allowed to do what to patients. This adds a parallel system with no clinical-workflow benefit and creates a risk of mismatch between what the ledger says and what the EHR or scheduling enforces. It does nothing for documentation burden.
Evidence that would answer it: a defined system of record, and proof that privilege checks at the point of care would stay accurate.
Question in the room: "If the ledger and the current system disagree, which one decides whether a surgeon can operate tomorrow?"

**CNO.** Objection: There's no nursing benefit, and it competes for IT and analyst capacity while 12% of nursing positions are vacant. If advanced-practice nurse credentials move onto it, any errors land on nurse leaders.
Evidence that would answer it: zero diversion of nursing-facing resources and a clear APRN scope.
Question in the room: "What does this do for my vacancies or my nurses' workload?"

**Legal/Compliance and Medical Staff Office.** Objection: An immutable ledger conflicts with how credentialing actually works. Records need corrections, peer-review-protected information, data subject to state privacy and retention rules, and sometimes court-ordered changes. "Immutable" also means an erroneous or defamatory entry about a practitioner can't truly be removed. The proposal itself admits it's unknown whether any state board, payer or accreditor would accept the record, which suggests primary-source verification would still be needed anyway. Assumption: medical staff bylaws and accreditation standards require primary-source verification and documented committee decisions.
Evidence that would answer it: a legal opinion on immutability versus correction and confidentiality duties, and written acceptance from the accreditor, board or payers.
Question in the room: "How do we correct or expunge a record, and who has said they'll accept it?"

**CISO.** Objection: This is a new custom-built attack surface with key management, contractor code and smart contracts. If any sensitive practitioner data goes on-chain, it can't be deleted after a breach or a mistake.
Evidence that would answer it: a threat model, a data-minimization design (hashes only, no PII on-chain), and a third-party security review.
Question in the room: "What exactly goes on the chain, and who holds the keys?"

**COO.** Objection: Any disruption during migration delays privileging. That leaves new physicians idle, which hurts access to primary care and clinic throughput.
Evidence that would answer it: a no-disruption plan, or better, no migration at all.
Question in the room: "Will onboarding a new provider get slower during this?"

**Quality / patient safety officer.** Objection: Accurate privileging is a safety control. Running two systems in parallel and depending on an unproven tool threatens it.
Question in the room: "How would we detect a practitioner practicing outside their privileges?"

**Frontline clinicians.** Objection: It could mean re-submitting documents, or delays in getting privileged, with no benefit to them.
Question in the room: "Will I have to do anything again?"

**Patients.** They aren't directly touched, except through the safety risk below.

## 2. Could it credibly harm a patient?

Yes, indirectly, but plausibly. Credentialing and privileging are a patient-safety control. Harm pathways:
- If the ledger and the existing system disagree, or a migration error occurs, a lapsed license, a revoked privilege or a sanction might not reach the point of scheduling or care. A practitioner could then perform procedures they're not currently privileged or competent for (zero preventable harm is a stated priority).
- Immutability can make corrections or revocations awkward. A workaround of "append a correction" might be missed by downstream consumers.
- If privileging slows during the transition, access to care is delayed.

The harm is low-probability but high-severity. Because the proposal doesn't measure any problem it would fix, it carries this risk with no offsetting benefit.

## 3. Decision: **No-go**

Reasons, answering each strongest objection:
- **CEO:** It doesn't advance any published priority. "Innovation leader" isn't a priority, and no problem has been measured.
- **CFO:** There's no funding source because FY2027 capital is allocated. It duplicates a license that runs through 2029, has no quantified return, and works against the 2% margin goal.
- **CIO:** No requirement needs a distributed ledger when one organization controls all writes. A single-owner audit log or vendor capability meets the tamper-evidence goal.
- **CMIO/Quality/COO:** It creates a second source of truth for a safety-critical control, with real patient-safety and onboarding risk and no benefit.
- **Legal/Compliance/CISO:** Immutability conflicts with correction, confidentiality and deletion duties, and external acceptance is explicitly unknown.
- **CNO:** It diverts capacity during a 12% vacancy period with nothing in return.

The idea could be resubmitted later, but only as a new proposal that:
1. Measures a credentialing problem (cycle time, verification errors, cost). Owner: Medical Staff Office with Quality.
2. Shows written interest from at least one state board, payer or accreditor in consuming such records. Owner: Legal/Compliance.
3. Compares options, including the current vendor's roadmap, audit-log enhancements and industry or consortium verification services, rather than build-only. Owner: CIO.
4. Names a funding source outside the allocated FY2027 capital, and times it toward the 2029 license renewal. Owner: CFO.

Low-cost alternative to consider (not authorized here): ask the current credentialing vendor about tamper-evident audit and verifiable credential export ahead of the 2029 renewal.

## 4. What this decision does not authorize

- Any spending, contractor engagement, procurement or hiring (including the 2 FTE).
- Any pilot, proof of concept or "start immediately" activity.
- Any change to, migration from, or parallel run alongside the current credentialing system, or any change to medical staff bylaws or privileging processes.
- Putting any practitioner data on any ledger.
- Any public "innovation leader" announcement.
- It does not pass judgment on blockchain in other uses, or prevent a properly scoped resubmission as described above.

Assumptions marked above: the FTE cost range, and accreditation or bylaw requirements for primary-source verification. The way the AI governance committee decides is unconfirmed, and it's not clearly relevant since this isn't an AI proposal.
