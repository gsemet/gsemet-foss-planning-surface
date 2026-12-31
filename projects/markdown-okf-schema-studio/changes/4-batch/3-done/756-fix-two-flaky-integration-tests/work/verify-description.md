# CR-756 description pass: VERIFIED

Head: 0ec8ab85fc8ac3022dac1aa050797e1abee2f94c
PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/924 (posted title and body, draft)
open: none

Short pass: D1 and the six wording points of the last check, plus the changed text. D2 to D4 carried.

## D1: the "CI green" box matches what was recorded (judged 0ec8ab85f, 18:36Z)

As posted: "pull request checks at 0ec8ab8; in two heavy runs at 0ec8ab8, integration (1) and the
frontmatter-schema, lifecycle-sync and rendering-core acceptance jobs are green in both (one run has a red
stress job, see Known gaps)".
`gh run view <run> --json headSha,status,jobs`, both at 0ec8ab85f:
- 53014313399: the four named jobs `success`, no red job (`gallery` still running).
- 53014319638: the four named jobs `success`, `stress (1)` `failure`, no other red job (`report` queued).
`gh pr checks 924`: every check `pass` or `skipping`.
"Known gaps" (find-in-preview, "Frame was detached", red in one run, green in the other): carried from
0ec8ab85f, verify.md claim 2: same job 164151613882, same head.

## Wording points of the last check (judged 0ec8ab85f)

`gh pr view 924 --json title,body,headRefOid`: all six are applied.
- Title names typing. "(`work-003-s1-typing`)" is gone. "(render 3 on the page where render 2 was expected)".
- "`just check` passed at 6768842 before the first push; TypeScript and the static checks pass at 0ec8ab8"
  (`static`, `static-unit`, `static-windows`, `static-windows-unit` pass at the head).
- "two of them in the refresh test": `evidence/lifecycle-sync-keyboard-failures.txt` lists two
  `work-002-s2-refresh` of the five sightings.
- No hard wraps: `body_html` has no `<br>`.

The posted body equals `work/pr-body.md` (only a trailing blank line differs).

## Carried

D2 (renders), D3 (matches the diff), D4 (facts have a proof): carried from 0ec8ab85f: same head, and
`git diff --no-index work/scratch/pr-body.checked-1.md work/pr-body.md` shows only unwrapped lines and the
points above.
