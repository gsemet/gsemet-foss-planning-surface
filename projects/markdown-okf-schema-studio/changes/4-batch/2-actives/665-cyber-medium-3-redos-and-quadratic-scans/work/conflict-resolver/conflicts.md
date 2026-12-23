# CR-665 restack from CR-663 (5bd8b351) onto CR-666 (171635fc)
result: done, 4 of 4 commits, HEAD b311a232 (was 2435df0c), nothing pushed
open: none
pending commit: requirements/tiers/log.md, 3 CR-663 bullets brought in by `merge=union` removed, STAGED and not committed (the role may not commit)
gate: `just check` at b311a232: FAILED (release-tests, unit); the 16 other steps passed
gate, release-tests: 10 failed, 884 passed; all in test/build/test_copilot_plugin_publish.py, "Cannot open shim file for read" (scoop node shim; CR-665 touches neither the test nor scripts)
gate, unit: 1 of 8339 failed, "a Save in the middle of the page compares positions in proportion to the number of threads": a stale out/ build of CR-663's commentPlanMemory.test.ts, absent from this tree
after the gate: removed the stale out/test files of CR-663; `just unit` and `just check` NOT rerun
after the gate: `requirements_log.py --check requirements/tiers/log.md` passes on the staged fix
log: conflict-resolver/check.log

## Hunks

### CHANGELOG.md, commit 08f0c283 (replayed as 94626e5e)
Kept the base's CR-661 and CR-666 lines and added the CR-665 line under them. Left out the CR-663 line: it was context from the old base, and CR-663's code is not on this base.

### CHANGELOG.md, commit 946b5999 (replayed as 2edd5061)
The commit rewords the CR-665 line. Took its new wording ("or runs it out of memory", PR #782); left the CR-663 line out again.

### requirements/tiers/log.md (no conflict: `merge=union`)
The union kept CR-663's last three bullets (REVIEW-014, EDIT-059, REVIEW-044) under CR-661's entry; they name tests that this tree does not have. Removed them; one blank line stays before the CR-665 heading.

### Commits 843c03fe (now 71898465) and 2435df0c (now b311a232)
Applied with no conflict.

## Intent check
With the staged fix, the added and removed lines of 171635fc..tree equal those of 5bd8b351..2435df0c, CHANGELOG.md aside.

## Stale build files removed (git-ignored)
out/test/page/modules/commentPlanMemory.test.js, out/test/core/mapping/rawCopyTreeEquality.test.js, out/test/core/mapping/rawCopyNumbered.js (and their maps)
