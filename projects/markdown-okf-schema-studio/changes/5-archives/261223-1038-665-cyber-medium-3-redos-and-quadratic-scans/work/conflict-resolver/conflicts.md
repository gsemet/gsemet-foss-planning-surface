# CR-665 restack from CR-663 (5bd8b351) onto CR-666 (171635fc)
result: done, HEAD bcf0d06a (was 2435df0c), 3 commits, no merge commit, worktree clean, nothing pushed
open: none
gate: `fnm exec --using=24 -- just check` at bcf0d06a: passed, all 18 steps (916.8 s)
log: conflict-resolver/check-new-head.log
earlier: `just check` at b311a232 failed (node shim in release-tests; a stale out/ test of CR-663 in unit), log conflict-resolver/check.log

## Hunks

### CHANGELOG.md, commit 08f0c283 (now ad841335)
Kept the base's CR-661 and CR-666 lines and added the CR-665 line under them. Left out the CR-663 line: it was context from the old base, and CR-663's code is not on this base.

### CHANGELOG.md, commit 946b5999 (now bcf0d06a)
The commit rewords the CR-665 line. Took its new wording ("or runs it out of memory", PR #782); left the CR-663 line out again.

### requirements/tiers/log.md, commit ad841335 (no conflict shown: `merge=union`)
The union kept CR-663's last three bullets (REVIEW-014, EDIT-059, REVIEW-044) under CR-661's entry; they name tests that this tree does not have. Removed them.
The old commit 2435df0c ("put a blank line before a requirements log heading", one blank line) is folded into ad841335 and dropped as a commit: replayed alone, the union would have brought the three bullets back.
Done with a rebase that stopped on the commit, the file staged, then `git rebase --continue`.

### Commit 843c03fe (now 3914bf0e)
Applied with no conflict.

## Intent check
The added and removed lines of 171635fc..bcf0d06a equal those of 5bd8b351..2435df0c, CHANGELOG.md aside.

## Stale build files removed (git-ignored)
out/test/page/modules/commentPlanMemory.test.js, out/test/core/mapping/rawCopyTreeEquality.test.js, out/test/core/mapping/rawCopyNumbered.js (and their maps)
