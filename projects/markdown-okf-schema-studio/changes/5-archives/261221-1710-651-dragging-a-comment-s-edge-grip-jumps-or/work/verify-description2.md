# Description re-pass 2, CR-651, PR 760 (body read from the forge with gh pr view 760, head c1d2f6f34dab9796b7090b8aedc6bb7fb980cfe7)
Result: VERIFIED (description)
Head: c1d2f6f34dab9796b7090b8aedc6bb7fb980cfe7

Head check: `git rev-parse HEAD` in the worktree = c1d2f6f34dab9796b7090b8aedc6bb7fb980cfe7, the PR head; no move past a proof.

## Failed items of the first pass
1. Test plan box on the new tests failing before the fix: now `- [ ] New or changed tests (**UNVERIFIED** that they fail on the previous code, see Known gaps)`. Unchecked and marked UNVERIFIED: fixed.
2. Summary claim about a release during a jump: now "so a release during a jump would have saved the wrong edge (**UNVERIFIED** in a real window)". Marked UNVERIFIED: fixed.
3. Known gaps lists the unproven test claim: "**UNVERIFIED:** that the new test fails on the previous code ... not rerun at the base. The counts in the table are the author's, not re-measured." Present. Both earlier Wording lines were applied.

## Other checks of the failed-items scope
Other unchecked boxes (local gates, evidence) have their reason stated; checked boxes Review, Verified, CI have recorded proof (task notes at c1d2f6f). No STALE mark. Renders (sections, table, details).

Note (not a fault): the observed jump behaviours in the Summary (end of block and back, one character) rest on the bug report and the author's counts, which Known gaps declares as the author's.
