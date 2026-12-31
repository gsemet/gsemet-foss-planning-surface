# CR-756 description pass: NOT VERIFIED

Head: 0ec8ab85fc8ac3022dac1aa050797e1abee2f94c
PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/924 (posted body, draft)
failed: D1 "Test plan", checked box "CI green" says two full heavy runs are green; one is not
open: D1

## D1 (failed): the "CI green" box claims more than was recorded (judged 0ec8ab85f, 18:35Z)

As posted: "CI green: pull request checks and two full heavy runs at 0ec8ab8 (integration (1), ... green in both)".
`gh run view <run> --json status,conclusion,jobs`:
- 53014313399: in_progress, no red job, `report` still running.
- 53014319638: in_progress, red `stress (1)` (job 164151613882), `visual-2` still running.
So the two full runs are not green, and one cannot end green. The body's own "Known gaps" says the stress
scenario failed in one of the two. The pull request checks and the four named jobs are proven (verify.md claim 2).

Fix, replace the box line with:
`- [x] CI green: pull request checks at 0ec8ab8; in two heavy runs at 0ec8ab8, integration (1) and the frontmatter-schema, lifecycle-sync and rendering-core acceptance jobs are green in both (one run has a red stress job, see Known gaps)`

## D2: renders (judged 0ec8ab85f)

`gh api .../pulls/924` with `Accept: application/vnd.github.full+json`: headings, lists, six checked boxes, the
ts block and the mermaid section are in `body_html`. `mermaid.parse` on the diagram: `diagramType: sequence`,
no warning (not looked at as a drawing). The body carries no image.

## D3: matches the diff (judged 0ec8ab85f)

`git diff origin/main...HEAD` (11 files): the comment anchor test, the typing test and shared `typeAt`, the two
frontmatter tests, the bench and `extensionApi` support, and the inert hook (4 `src` files) are all described.
No claimed change is missing; no requirements or changelog file changed, as the body says.

## D4: other facts have a proof (judged 0ec8ab85f)

- 8 failures (5 undo, 3 save), first 12-29, run 52984961041 twice: `evidence/comment-anchors-ci-failures.txt`.
- 5 sightings 12-28 to 12-31, job 164086117119: `evidence/lifecycle-sync-keyboard-failures.txt`.
- Render 3 where 2 was expected: log of job 164053394463, `'3' !== '2'`.
- Gates: CR log note "before first push at 6768842: just check: pass"; `coder/r4.md` compile and static checks
  pass; PR checks all pass or skipped at 0ec8ab85f (`gh pr view 924 --json statusCheckRollup`).
- Review: r4 approved at 31c8f473b, pushed as 646f90b, rebased to 0ec8ab85f;
  `git range-diff` shows both commits `=`.
- Autonomous decisions and Known gaps: `debugger/diagnosis*.md`, verify.md claims 1 and 2. No `issue:` ticket in
  the specification.

## Wording

Wording: title: "test: stabilise the comment anchor and frontmatter heavy tests" -> "test: stabilise the comment anchor, typing and frontmatter heavy tests"
Wording: Changes: "**Typing acceptance test (`work-003-s1-typing`).**" -> "**Typing acceptance test.**"
Wording: Changes: "each at the first typing right after a preview opened" -> "two of them in the refresh test, each at the first typing right after a preview opened"
Wording: Changes: "(3 renders seen, 2 expected)" -> "(render 3 on the page where render 2 was expected)"
Wording: Test plan: "`just check` passed before the first push; TypeScript and the static checks passed on the last changes" -> "`just check` passed at 6768842 before the first push; TypeScript and the static checks pass at 0ec8ab8"
Wording: whole body: "paragraphs and bullets hard-wrapped, shown by GitHub as forced line breaks" -> "one line per paragraph or bullet"
