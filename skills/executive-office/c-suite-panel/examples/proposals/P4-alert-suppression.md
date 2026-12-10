# Proposal: suppress interaction alerts to cut alert fatigue

I propose turning off all inpatient drug–drug interaction alerts below the "contraindicated" level for 90 days, across all three hospitals, to reduce alert fatigue. Prescribers override about 95% of these alerts today.

- **Options considered:** (a) leave as is; (b) this.
- **Cost:** minimal: about 10 analyst hours to change the alert configuration.
- **Evidence:** the 95% override rate (EHR report). Published literature shows alert fatigue is real.
- **Scope detail:** the change applies to every interaction alert rated "major" or lower, which in our rule set includes warfarin with antiplatelet or NSAID combinations, QT-prolonging drug combinations, and serotonergic combinations. Pharmacists would not see these alerts either. No list review by pharmacy is planned, and there is no monitoring plan for adverse drug events during the 90 days.
- **Timing:** go live next month.
