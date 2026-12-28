# CR-721 description pass (PR 863), second pass
Result: VERIFIED
Head: 3c6f3e21022a9c366e985cf3ab3f97ff92248614
open: none

## Claims (judged at 3c6f3e21022a9c366e985cf3ab3f97ff92248614)

Scope: the failed item and the Wording lines of the first pass, and the text they changed; the rest is carried from 3c6f3e2: text and head unchanged.

- Posted text: `gh pr view 863 --json title,body,headRefOid,baseRefName,isDraft` (saved in scratch/pr-posted.json) equals pr-body.md after line-ending normalisation (`posted==file True`); headRefOid is the judged head, equal to `git rev-parse HEAD`; base main; still a draft. `git diff --no-index scratch/pr-body.checked-1.md pr-body.md` shows only the four lines below; no section or table changed, so it renders as before.
- Impacts, was failed: now met. "No visual change: only which match stays current after a late answer differs; the find bar and the highlights look the same." gives the reason the PR guideline asks. `git diff --stat origin/main...HEAD`: the only source file is src/page/modules/findBar.ts (10 lines), no style file.
- Wording 1 (Test plan): applied. "5 of the 8 fail on the previous code; the other 3 pin behaviour that does not change": `git diff origin/main...HEAD -- test` adds 8 tests (2 and 3 from two loops, 2 single in findBar.test.ts, 1 in ownScroll.test.ts); verifier/evidence/before-after.md gives 5 failing on the base (88 of 93), and verify.md C2 gives the other 3 passing on base and head.
- Wording 2 (Deliverables): applied; same fact, proven by verify.md C1 and C4.
- Wording 3 (Changes): applied; same fact, proven by verify.md "Added dry-run test".
- No image to look at.
