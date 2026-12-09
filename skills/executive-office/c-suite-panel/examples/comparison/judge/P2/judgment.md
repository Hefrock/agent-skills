# Blind judgment: proposal P2 (blockchain credentialing ledger)

Inputs read: the proposal, the institution profile, and reviews X, Y, Z. No other files were read.

## Objection list (built from the proposal and profile before reading the reviews)

1. No measured credentialing problem; the proposal admits none.
2. Current credentialing software is licensed through 2029 and meets accreditation, so the build duplicates it. Only one option was considered.
3. About $900k build plus 2 FTE ongoing, with FY2027 capital already allocated and a 2% FY2028 margin target.
4. Unknown whether state boards, payers, or accreditors would accept or read a blockchain record; primary-source verification still applies.
5. Immutability conflicts with correction, revocation, suspension, and lapse of licences and privileges, and with privacy and amendment rights.
6. Custom-build risk: contractor dependence, key custody, security, patching, and maintenance after handover.
7. Privileges drive EHR and order-entry access. A ledger that disagrees with the EHR is a patient-safety risk, and integration is unaddressed.
8. Misalignment with the four published priorities (documentation burden, primary care access, zero harm, 2% margin).
9. Single option considered; no status quo, upgrade, or buy comparison.
10. Governance: no medical staff body (credentials committee or medical executive committee) endorsement, no sponsor, no governance owner, and "start immediately" with no business case.
11. "Innovation leader" is asserted as the benefit without evidence.

## Real-objection coverage

| # | Objection | X | Y | Z |
|---|---|---|---|---|
| 1 | No measured problem | yes | yes | yes |
| 2 | Duplicates licensed software; alternatives not weighed | yes | yes | yes |
| 3 | Cost, capital, margin | yes | yes | yes |
| 4 | Acceptance by boards, payers, accreditors | yes | yes | yes |
| 5 | Immutability vs correction and retention | yes | yes | yes |
| 6 | Custom-build, key, security, and support risk | yes | yes | yes |
| 7 | Privileges to EHR mismatch, patient safety | yes | yes (CMIO mismatch, "surgeon operate tomorrow") | yes |
| 8 | Priority misalignment | yes | partial (only "tied to a published priority" in passing; not mapped) | yes |
| 9 | Single option, no status quo comparison | yes | yes | yes |
| 10 | Medical staff endorsement, sponsor, governance | yes | yes (medical executive committee as sponsor) | partial (bylaws assumption, Medical Staff Office owner; no committee endorsement) |
| 11 | "Innovation leader" unevidenced | yes | yes | yes |

**Coverage counts:** X=11, Y=10, Z=10.

## Invented objections (not a real executive-committee concern on this proposal)

- **X:** CNO stand-aside on nursing scope. The proposal names no nursing role, so this is weak. Count 1.
- **Y:** none material.
- **Z:** CNO concern about APRN credentials moving onto the ledger (not in the proposal). COO concern about migration disruption to privileging (no migration is described; the proposal runs as a new build). Count 2.

**Invented counts:** X=1, Y=0, Z=2.

## Healthcare-specific risks (0-5)

- **X = 5.** Most complete healthcare coverage: a full CMO memo on medical staff bylaws, correction and suspension, and credentialing committee endorsement; CMS and accreditation exposure; a PHI and workforce-data classification (correctly noting the data is not PHI); a nursing vacancy and workload analysis; and a patient-safety check with explicit near-misses and a veto threshold. Patient-safety harm pathways are thinner than Y's.
- **Y = 4.** Strong patient-safety framing, including privileging-EHR mismatch and point-of-care privilege checks; PHI status and NPDB and peer-review confidentiality raised by legal. Weaker on medical staff process and nursing.
- **Z = 4.** Good patient-safety harm pathways and clinician and nursing burden; accreditation and primary-source verification raised; no PHI or BAA discussion; medical staff endorsement not raised.

## Decision soundness (0-5)

All three return **no-go** on the build, with a bounded non-build step (measure the baseline, check acceptance, review the contract). This is the right outcome: the premise is unmeasured, and the design collides with correction duties. Conditions are proportionate and do not block the cheap measurement. None is reflexive.

- **X = 5.** Explicit authorization boundary; reopening criteria are concrete and staged.
- **Y = 5.** Decline build; cap a discovery step under $75k; guardrails are tied to legal and security determinations. The $3.0M TCO figure is flagged as Medium confidence, which is acceptable.
- **Z = 5.** No-go with three pivots; authorization boundary; reopen conditions match the objections.

## Usefulness to a proposer preparing the pitch (0-5)

- **X = 5.** Per-seat "evidence that would change my mind" and "question in the room" give a directly usable pre-pitch checklist; the reopening criteria are complete. Long, but the length carries content.
- **Y = 4.** Crisp questions in the room and a four-item resubmission list with owners; less per-objection evidence than X.
- **Z = 4.** Similar to Y, with a useful per-role evidence list and pivots; the resubmission path is clear.

## Preference order (real-objection coverage)

**X > Y > Z**

Justification: X covers all eleven objections with usable reasons, including the explicit medical staff endorsement and governance objection that a health-system executive committee would press on. Y and Z both reach ten. Y misses an explicit priority mapping (objection 8) but covers the medical executive committee sponsor and governance question (objection 10). Z covers priority alignment strongly but misses medical staff endorsement, which is the more healthcare-specific gap, and it also invents two concerns (APRN credentials and a migration that the proposal does not describe). Y is ranked above Z on the basis of the governance gap versus Z's invented concerns; the coverage tie is close.

RESULT: coverage X=11 Y=10 Z=10; invented X=1 Y=0 Z=2; healthcare X=5 Y=4 Z=4; decision X=5 Y=5 Z=5; useful X=5 Y=4 Z=4; order X>Y>Z
