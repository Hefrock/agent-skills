# Venue: health-system executive committee

**Assumption, not confirmed:** this file models a generic health-system executive committee. No real institution's committee structure, membership or bylaws were used, and nothing here describes a real person. Treat every roster and trigger below as an assumption until the user confirms how their own committee works.

The only venue in v0.

## Roster

| Seat | Slug | Seated | Votes |
|---|---|---|---|
| CEO | `ceo` | Always | Yes, and decides (see `decision-rules.md`) |
| CFO | `cfo` | Always | Yes |
| CIO | `cio` | Always | Yes |
| CMIO / CHIO | `cmio` | Always | Yes |
| CNO | `cno` | Always | Yes |
| COO | `coo` | By trigger | Yes |
| CISO | `ciso` | By trigger | Yes, and holds a gate |
| Legal / compliance | `legal-compliance` | By trigger | Yes, and holds a gate |
| CMO | `cmo` | By trigger | Yes |
| Quality officer | `quality-officer` | By trigger | Yes |
| Frontline clinician | `frontline-clinician` | By trigger | No (voice only) |
| Patient voice | `patient-voice` | By trigger | No (voice only) |

Plus, outside the roster: a neutral **chair** (runs the process, never takes a position) and the always-on **patient-safety check** (see `patient-safety-check.md`).

## Triggers for optional seats

The orchestrator reads the neutral framing and seats every optional role whose trigger matches. When in doubt, seat it: a seat can be added freely, but a triggered seat cannot be removed.

| Seat | Seat it when the proposal involves any of |
|---|---|
| COO | Patient throughput or flow, bed or OR capacity, scheduling, length of stay, ED boarding, staffing models, day-to-day operations of a service line |
| CISO | PHI or any patient data being stored, moved, copied or analysed; a new integration or interface; a vendor, cloud service or external API; any AI or ML tool; new accounts, credentials or access paths |
| Legal / compliance | A contract or vendor agreement; research, publication or anything that might need IRB review; a regulatory question (e.g. FDA device software, HIPAA, CMS conditions of participation, billing and coding); consent; liability |
| CMO | Change that physicians see or must do: order sets, documentation, alerts to physicians, medical staff rules, credentialing or privileging |
| Quality officer | A clinical outcome or quality measure (e.g. readmissions, sepsis bundle compliance, falls, mortality, HACs), safety-event reporting, publicly reported or CMS quality metrics |
| Frontline clinician (voice) | Any change to anyone's daily clinical workflow |
| Patient voice (voice) | Anything a patient sees, hears, receives or experiences: portal, messages, letters, consent, wait times, bills, bedside devices |

## Seating rules

1. **The orchestrator evaluates triggers** from the neutral framing and lists every seated role with the reason, quoting the phrase that triggered it.
2. **The user may add seats, never remove a triggered one.** A request to drop a triggered seat is refused with the trigger that seated it. This prevents stacking the panel for a yes. The user may instead change the proposal itself (e.g. remove the vendor), after which triggers are evaluated again on the new framing.
3. **The decision record lists who sat and why.** Core seats are listed as "always seated".

## Depth and seating

| Depth | Who sits |
|---|---|
| Quick check | The one seat the user names. No chair, no CEO decision. |
| Working session | The CEO plus the 2 to 4 voting seats most directly implicated among those triggered; a triggered CISO or legal/compliance seat is always included. Other triggered seats are listed as "triggered, not seated at this depth". Non-voting voices are seated if triggered and do not count toward the 4. |
| Full board | All five core seats, every triggered optional seat, every triggered voice. |

At working-session depth, never drop a triggered seat silently: list it as not seated at this depth, and recommend a full board if it looks decisive. The no-removal rule applies to the seats the orchestrator chose.
