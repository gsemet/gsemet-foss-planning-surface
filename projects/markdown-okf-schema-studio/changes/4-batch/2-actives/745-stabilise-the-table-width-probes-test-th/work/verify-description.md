# CR-745 description check: VERIFIED

Head: b9c26872f3c5769c9713745421b7d707ed8181c9
Short pass on failed item F1 (Impacts), against the body posted on PR 896 (draft).
open: none

## F1. Impacts matches the diff: VERIFIED at b9c2687

- `gh pr view 896 -R gsemet/markdown-okf-schema-studio --json body,title,headRefOid,isDraft`: headRefOid b9c2687;
  Impacts reads "No visual change and no product code: tests, the project guidelines (the new exception) and one
  related sentence of `docs/how-we-test.md`." Same text as `work/pr-body.md`.
- `git diff --stat origin/main...HEAD`: `docs/how-we-test.md`, `requirements/guidelines/project.guidelines.md`, four
  files under `test/`; nothing under `src/`. The diff of the two documents is the new exception and its wording, and
  one sentence of `docs/how-we-test.md`.

## Wording

Both lines of the earlier pass appear applied in the posted Test plan. The rest of that pass is carried from b9c2687:
same head.
