# CR-751 description of PR 913: VERIFIED

Head: 403fc525b026818ca69683870bf8a91a72ad4a24

open: none

Second pass: only the failed item D5 and the four Wording lines. Only the description was judged (`verify.md`, VERIFIED at this head, is not rejudged). Names only, no case form.

## Claims (judged at 403fc525b)

D5: pass, decisions. `gh pr view 913 --json body,headRefOid`: "Autonomous decisions" is gone; "Human decisions" holds the known-limit bullet (this release, handled separately), as `02-answers.md`, "Case 30 (2026-12-29, the user's decision)", records it, and its first bullet now says "Every other known case".

Wording applied: pass, all four. `git diff --no-index work/scratch/pr-body.checked-1.md work/pr-body.md` shows the Test plan, Impacts, Changes and Known gaps lines as asked, and no change besides them and D5.

Posted text: pass. `gh pr view 913 --jq .body` against `work/pr-body.md`: equal but for one final blank line. Worktree `rev-parse HEAD`, `ls-remote` of the branch and the PR's `headRefOid`: 403fc525b. `gh pr checks 913`: every check that ran passes.

D1 to D4: carried from 403fc525b: same head; the text changed only as above.
