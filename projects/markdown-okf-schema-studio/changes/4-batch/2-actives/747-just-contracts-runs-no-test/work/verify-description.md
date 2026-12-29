# CR-747 description check, PR 900: VERIFIED

Head: 802e38f3948b157cc5ce66ea6d2553a01c853d85
open: none
Wording: 0

Second pass: the failed item and the two wording lines only, on the posted body.
Posted text = `work/pr-body.md` = `work/scratch/pr-body.checked-2.md`. PR head = worktree head = the SHA above.
Code claims are not judged again: `verify.md` stands.

## Decisions listed (802e38f): holds

- `gh pr view 900 --json body`: the section "Autonomous decisions" is there, with both decisions.
- `02-answers.md`: "Decided by the Chief of Staff (2026-12-29), a tool chain gap with no product behaviour": Q1 (a) remove `just contracts`, Q2 an empty pattern fails. The posted reason and both lines say the same.
- The alternatives named (Sphinx contract, future contract test files) are options (b) and (c) of Q1 in `03-change-spec.md`; "The request does not ask for it" (Q2) matches the second line.
- `chantier log CR-747`: no later decision and no word of the user on either; one round.

## Wording lines of the first pass (802e38f): applied

- `git diff --no-index work/scratch/pr-body.checked-1.md work/pr-body.md`: "glob pattern" in Summary and in the Deliverables table, plus the new section; nothing else changed.

## Posted form (802e38f): holds

- `gh pr view 900 --jq .body | git diff --no-index --ignore-blank-lines --ignore-space-at-eol work/pr-body.md -`: no difference.
- `gh api .../pulls/900` as HTML: the new section renders as a heading, a sentence and a two-item list; the rest renders as before; no image.
- `gh pr view 900 --json headRefOid,title,isDraft,state`: head 802e38f, title unchanged, open draft.
- `gh pr checks 900`: every run check passes, real VS Code jobs skipped.

## Carried

carried from 802e38f: same head and same text apart from the changes above: claims against the diff, local and CI counts, Review box, impacts, known gaps.
