# CR-702 PR description check: VERIFIED

Head: c0fa161bb07e75a39cdef831813ba94ba8df42ca

open: none

PR #824, posted body. Only the failed item of `verify.md`, its three wording lines and what changed with them were judged; C1 to C7 stay as `verify.md` records them.

## Posted text

Judged at c0fa161bb07e75a39cdef831813ba94ba8df42ca. `diff` of `gh pr view 824 --json body` (CR removed) with `work/pr-body.md`: one difference, a final blank line. `gh api repos/gsemet/markdown-okf-schema-studio/pulls/824` with the full media type: head.sha c0fa161b, and `body_html` renders the headings Summary, Changes, Impacts, Autonomous decisions, Blast radius and Test plan, the lists and six task boxes. No image, no fold.
`git ls-remote origin`: branch at c0fa161b, `main` at 98d52a9f. The head did not move.

## Autonomous decisions (the failed item)

Holds at c0fa161bb07e75a39cdef831813ba94ba8df42ca. `body_html` has the section, with one item: the very long non-Latin name is accepted as a limit, with no further speed work, not a regression.
Proof of the decision: CR-684 `02-answers.md`, "Round 5": "long non-Latin identifiers are outside evidence C2 [...] it is not a regression. [...] names this limit in the pull request. No further speed work in this change." The item names no role as the doer.
"the published grammar of Shiki takes the same time": CR-684 figures carried in `verify.md`, "C4" (5.6 to 7.2 s at the head, published 5.5 to 7.1 s).

## Wording lines

All three applied at c0fa161bb07e75a39cdef831813ba94ba8df42ca, read in `body_html`:
- Summary: "such a line can take several seconds (4.1 to 7.2 s measured on a loaded Windows 11 machine)".
- Summary: "the published C# grammar of Shiki, the library that colours code blocks".
- Changes: "the known issue of the code highlighting requirement (`SwRS-MDOKFSTUDIO-GFM-007`)".

## Still true around the change

At c0fa161bb07e75a39cdef831813ba94ba8df42ca. `git diff --stat origin/main...HEAD`: the four files the body names, 5 insertions, 3 deletions.
"CI green" unchecked: `gh pr checks 824` shows `visual-scope` pass, the other jobs that run still pending, the rest skipped.
Review box: `chantier log CR-702` has `r1 inspector approved at 98d52a9f` and the move to `head=c0fa161b`; `verify.md` "PR description" compares the reviewed diff with the head's.
No path, username or home folder in the body text read.
