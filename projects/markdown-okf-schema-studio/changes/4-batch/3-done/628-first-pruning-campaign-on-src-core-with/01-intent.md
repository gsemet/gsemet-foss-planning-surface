# First pruning campaign on `src/core` with chantier's Pruning Driver

From the user, relayed by chantier's Chief of Staff, 2026-12-12. **Do this after chantier's release that ships the Pruning Driver is published, and after the item "Studio's rules for a pruning campaign" is merged.** Until then, leave it in the inbox.

## Why
chantier's Pruning Driver (chantier CR-632, merged 2026-12-12) has never run a real campaign. Studio is its first case: it has StrykerJS (`just mutation-core`), a report with the tests that kill nothing and a greedy set of redundant tests, and an earlier CR-450 whose note proposed removal rules.

## What to ask
A pruning CR (a CR whose specification carries `kind: pruning`) on `src/core`, by sub-folder:
- the Driver proposes a plan (tool, scope, duration, cost estimate) and the user says yes before the long run; a run longer than one 90-minute hold is cut into runs that fit one hold;
- the whole sub-folder is run, never a sample, before a removal;
- each lot is proved by the Verifier at its exit; the mutation score and the coverage of the touched sub-folder fall by at most 1 point and never go under 80 % without the user's agreement (some sub-folders stand under 80 % today: no fall at all there);
- the Driver adds the obvious tests for the holes it meets and opens findings for the serious ones;
- the user reads, after the campaign, how the role did (what it removed, what it kept, the cost, the time), so chantier can keep what holds for any project.
