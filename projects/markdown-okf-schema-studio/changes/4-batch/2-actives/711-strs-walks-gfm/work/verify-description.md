# CR-711 description check: VERIFIED

Head: ea03dd805c71f216b8ede60a1b3d13eb2f07a8aa

open: none

Short recheck of D2 on the body of PR 851 as posted (draft, base main); equal to work/pr-body.md but for a final newline.
The full pass is verify.md and is not judged again here.

## D1 renders: PASS (ea03dd80)

`gh api .../pulls/851 -H "Accept: application/vnd.github.html+json" --jq .body_html`: the seven sections, the three tables and the fold with its summary are there. No image, so no look.

## D2 matches the diff: PASS (ea03dd80)

- `git diff HEAD~1 HEAD -- docs/how-we-test.md requirements/guidelines/project.guidelines.md`: both now list `code-blocks` and `gfm` among the groups with acceptance files. The new bullet of Changes says exactly that.
- `git diff --name-only HEAD~1 HEAD`: package.json, .github/workflows/ci.yml, test/, requirements/ and docs/how-we-test.md; nothing under src/. "Tests, CI, requirement files and contributor documentation only" (Impacts) and the grade line of Blast radius now hold.
- `git diff --no-index scratch/pr-body.checked-1.md pr-body.md`: four edits only (Summary wording, the Changes bullet, Impacts, Blast radius).

## D3 stated facts have proof: PASS (ea03dd80)

carried from ea03dd8: the statements judged are unchanged and the head has not moved. `gh pr checks 851` rerun now: no failure, heavy jobs skipped.

## D4 gaps, decisions, ticket, Review box: PASS (ea03dd80)

carried from ea03dd8: those parts of the text are unchanged.

## Wording

None left: the Summary replacement of the last pass is applied.
