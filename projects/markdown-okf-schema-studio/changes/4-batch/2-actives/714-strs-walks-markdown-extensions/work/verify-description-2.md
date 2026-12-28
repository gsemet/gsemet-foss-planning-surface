# CR-714 description pass 2 (PR 852)

Result: VERIFIED (D1 and D2 of verify-description.md now match the diff)
Head: fbb2a7e26438e01c18af4755956d9286a991c6a0
Posted body = work/pr-body.md = work/scratch/pr-body.checked-2.md (trailing blank line aside)
open: none

## Judged at fbb2a7e

Proof of the posted text: `gh pr view 852 --json headRefOid,baseRefName,isDraft,body`: head fbb2a7e, base main, draft; `diff --strip-trailing-cr` of the body against pr-body.md: one trailing blank line.

D1: PASS. Posted: "`html-policy.test.ts`: 004 S2 and S3 added; 005 S1 removed from the test of a mapped block that keeps its `tabindex`."
    `git diff origin/main...HEAD -- test/security/html-policy.test.ts`: `MDEXT-005#S1` removed above "a mapped block that already carries a tabindex keeps it, ..."; `004#S2` and `004#S3` added above the span style test.

D2: PASS. Posted: "`radioSelect.test.ts`: the test that moves the `x` now marks 006 S1 only, and the test with two selected options 006 S2 only."
    `git diff origin/main...HEAD -- test/core/edits/radioSelect.test.ts`: "selecting an option writes (x) on it ..." loses `006#S2`, keeps S1; "with two selected options ..." loses `006#S1`, keeps S2.

The other lines changed since pr-body.checked-1.md (`git diff --no-index`) are the wording replacements of pass 1; they add no claim without a proof there.
No user name, home folder or STALE mark in the posted body (grep: 0).
