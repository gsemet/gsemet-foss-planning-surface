# CR-706 verification (description pass 4, short)

Result: VERIFIED
Head: 4d441ba4a920a920e339268518a737bbd2968981
open: none
Judged: the failed item D1 and the changed Test plan line, on the body posted on PR 846.

## Claims

D1 VERIFIED, at 4d441ba. Posted (`body_html`, `scratch/verifier-desc4.html`): "CI: `table-editing` joins the acceptance matrix, and the comment on the acceptance time limits (unchanged: 5 minutes for the job, 3 for the test step) now records its measures." `git diff origin/main...HEAD -- .github/workflows/ci.yml` (merge base 1b846272): the matrix gains `table-editing`; the comment now gives "table-editing: job 77 s, test step 31 s" with the other measures; `timeout-minutes: 5` is unchanged context, and the base file has 5 for the job and 3 for the step.

D2 VERIFIED, at 4d441ba. `gh pr view 846 --json body` against `pr-body.md`: `git diff --no-index --ignore-blank-lines --ignore-space-at-eol` exit 0; head 4d441ba, draft. `body_html`: 10 h2, 6 folds, 7 tables, no image, no user mention; no user name, home folder, STALE mark, 451b896 or 66d92d1. The changed Test plan line renders, checked: "... shown to fail when its path is broken; the use-case walks are in the table below".

D3 VERIFIED, carried from 4d441ba: the lines it judged are unchanged since `scratch/pr-body.checked-3.md` (`git diff --no-index`: only the CI bullet and the New tests line).
D4 VERIFIED, carried from 4d441ba: same text and head; `gh pr checks 846` run again, all pass or skipping.
D5 VERIFIED, carried from 4d441ba: job times unchanged in the text, same head.
D6 VERIFIED, carried from 4d441ba: walk times unchanged in the text, same head.
D7 VERIFIED, carried from 4d441ba: walk breaks unchanged in the text, same head.
D8 VERIFIED, carried from 4d441ba: shortcut search unchanged in the text, same head.
D9 VERIFIED, carried from 4d441ba: Known gaps and Human decisions unchanged in the text; "and the behaviour is reasonable" matches the owner's rule as relayed to this CR, so it stays.
