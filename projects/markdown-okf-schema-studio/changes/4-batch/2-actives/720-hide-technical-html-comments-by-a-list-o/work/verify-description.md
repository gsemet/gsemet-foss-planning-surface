# CR-720 description of PR 861: VERIFIED

Head: 954f4eea7027571b8d604009e22f203cbb8f1dbc

open: none

Short pass: the failed items F1 and F2 and the one Wording line only, on the body as posted
(`gh pr view 861 --json body`, copy `scratch/pr-body.posted-3.md`). It equals `pr-body.md` plus the attribution
footer. The rest is carried from the check before, same head.

## Items

- F1 fixed @954f4eea: "Impacts" now holds the caption sentence, both screenshots and their captions; they left
  "Deliverables", which keeps the setting sketch, the code sketch and the flowchart. Same image URLs as judged
  before (carried: the images did not change).
- F2 fixed @954f4eea: "Autonomous decisions" now lists the trimming and dropping of entries, and the user-level
  requirement left as it is. Proof: `02-answers.md` Q2 and Q4; `git diff origin/main...HEAD` has
  `.map((entry) => entry.trim())` and a test reading `[..., "", "   ", " markspec: ", "note "]` as
  `["markspec:", "note"]`; `verify.md` C16 (StRS-REVIEW-004 unchanged).
- Wording applied @954f4eea: the Review line reads "carried from f572294 over a rebase whose only conflict was in
  the changelog".
