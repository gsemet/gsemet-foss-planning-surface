# CR-129 description pass: PR 114

Result: VERIFIED. The four items failed last time are fixed in the posted description.
Head: 30db8d203280d7549eb2cb6e03c971f3a1a11e8c
open: none

## Judged

Short pass on the four failed items, posted body of https://github.com/gsemet/okf-schema/pull/114 at 30db8d203280d7549eb2cb6e03c971f3a1a11e8c.
Paths are relative to this `work/` folder.

- Posted text (30db8d2): `gh pr view 114 --json body --jq .body | diff --strip-trailing-cr -B - pr-body.md`: equal.
- Change since the first check (30db8d2): `git diff --no-index scratch/pr-body.checked-1.md pr-body.md`: three bullets changed or added (purge duration, Ctrl-C, Deliverables list) and one added (Human decisions). Nothing else.
- Head (30db8d2): `git rev-parse HEAD` in the worktree and the PR's `headRefOid` are both 30db8d203280d7549eb2cb6e03c971f3a1a11e8c.

## Items

- Known gaps, purge duration (30db8d2): "1336 requirements with 672 retired ... about 15 s to preview and 25 s with `--yes`". `verifier/evidence/description-facts.log`: preview 15 s, `--yes` 22 s; `verifier/evidence/c21-scale.log`: preview 16 s, `--yes` 25 s (Windows). Holds.
- Description, "one that cannot be put back is named with its copy" (30db8d2): `verify.md` C16, `verifier/evidence/failures.log` (40 checks, 0 failed). Holds.
- Deliverables, "README, CLI reference and other documentation pages, ..." (30db8d2): `git diff --stat origin/main...HEAD` lists `README.md`, seven `docs/source/` pages, `docs/spec/okf-rec.md`, the skills, the shared guideline and `showcase.py`. Holds.
- Human decisions, "The shared guideline allows this path and no other." (30db8d2): `02-answers.md` line 9 and `03-change-spec.md` line 35 give the same sentence; the guideline diff says `purge` "is the only way to delete a published one". Holds.

## Carried

- carried from 30db8d2: same head, text unchanged outside the items above: rendering and image look, other diff claims, checklist, CI, other decisions, the other Known gaps line. First check's proofs: `verifier/evidence/description.png`, `verifier/evidence/description-facts.log`, `gates/20261227-135704.log`, `verify.md`.
