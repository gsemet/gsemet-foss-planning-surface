# Description pass 2, PR 752, head 568e63a55c248e332be900c6f7d65cbef2dfde60
Result: VERIFIED
Head: 568e63a55c248e332be900c6f7d65cbef2dfde60
open: none

## Judged at 568e63a5 (body read with `gh pr view 752 --json body`, saved as work/scratch/pr-body.checked-2.md)
- Failed item: Internal references now says "CR-647 (PR 753, test fix, open, targets main)". `gh pr view 753 --json state,baseRefName` -> {"state":"OPEN","baseRefName":"main"}. Matches. fixed.
- Rest unchanged: `diff pr-body.checked-1.md pr-body.checked-2.md` -> only line 58 (that line) plus a trailing blank line. All other proofs of pass 1 carried from 568e63a5 (same head, same body).
