# CR-698 description pass: VERIFIED
Head: 5eaabdfdb13352cd957579287d5526b18b3797dc
open: none
Judged: only D1 and the 5 Wording items of the last pass, and the change since it, on the body of https://github.com/gsemet/markdown-okf-schema-studio/pull/842 as posted.

## D1. VERIFIED (5eaabdf)

`gh pr view 842 --json body`: the bullets on the renamed element and on the announced button are under "Autonomous decisions" and no longer under "Human decisions", matching pick-element-Q2 and Q3 of `02-answers.md` (settled by the Griller).

## Wording items: all applied (5eaabdf)

`git diff --no-index scratch/pr-body.checked-1.md pr-body.md`: these changes and D1, nothing else.

- Changes, "finds the element again, even if lines moved it": applied.
- Impacts, why the second table is after only: applied; `verifier/evidence/before-after.md` backs it (hover and click show nothing on 1001294, the comment box has no before).
- Known gaps, "by a script in Chromium": applied; C10 of `verify.md` (`verifier/flow-checks.js`).
- Human decisions, Set target: added; answer 14 in `02-answers.md`.
- Blast radius, grade legend: removed.

## As posted

- `gh pr view 842 --json body` against `work/pr-body.md`, `git diff --no-index --ignore-space-at-eol --ignore-blank-lines`: exit 0. `headRefOid` 5eaabdfdb13352cd957579287d5526b18b3797dc, unchanged.
- `body_html` (`scratch/pr842-body.html`): 10 sections, 1 Mermaid block, 2 tables, 12 images, 6 checked boxes, as at the last pass. No image link changed in the diff, so none reopened.
