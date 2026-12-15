# Answers

Grilled with the owner, 2026-12-15:
- first-pruning-campaign-Q1: the Pruning Driver measures first (StrykerJS report) and proposes the first sub-folder, the duration and the cost; the owner says yes to the plan before any removal. No sub-folder is named in advance.

Settled by the Chief of Staff (routine gaps, 2026-12-15):
- The CR carries `kind: pruning` and runs after CR-627 (Studio's rules for a pruning campaign) is merged. chantier's release that ships the Pruning Driver (v0.18.0) is published (2026-12-12).
- How coverage is measured is left to the campaign's plan, which the owner approves.
- Everything else is the intent's list (plan before the long run, whole sub-folder never a sample, each lot proved by the Verifier, obvious tests added for holes, a report on how the role did).

Destination: the batch, last, after CR-627 is merged; it needs the owner's machine time for long runs (the owner decides when).
Grilled enough: yes. Spec critic: no.

- first-pruning-campaign-Q2 (CoS): the CR stops after the first sub-folder; the owner reads how the role did, then the next sub-folders are filed.
- first-pruning-campaign-Q3 (CoS): no second owner yes on the list of tests; the pull request shows every removal before the merge.
- "Measures first" = a short timing run on a sample; the whole sub-folder runs after the owner's yes to the plan.
- Owner's answer (rules Q3, 2026-12-15): the prudent rule of 2026-11-22: only tests that kill no mutant are removed; no redundant test is removed. This CR follows it.
- Depends on CR-627 (`studio-rules-for-a-pruning-campaign-writ`).
- first-pruning-campaign-Q4 (CoS, 2026-12-15): "kills no mutant" is judged in the sub-folder, and before any removal the Driver also runs the files of other sub-folders that the candidate tests reach; a final run on all of `src/core` (about 7.4 h) is decided after the first campaign.
