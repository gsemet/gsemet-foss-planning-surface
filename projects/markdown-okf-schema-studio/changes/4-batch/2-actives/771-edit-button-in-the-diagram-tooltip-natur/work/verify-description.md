# CR-771 description pass: VERIFIED

Head: 89543675f95741aad63e1da1fb3511e0d07f4ff5

- open: none. Wording: 3, below.

Checked: the body of PR 943 as posted (equal to `work/pr-body.md`, `diff -B` of `gh pr view --json body`: no difference), `headRefOid` 89543675f, base `main`.

## Results, all at 89543675f

- Renders: sections, two tables and lists well formed. The eight image URLs (commit af95f545) download with `curl -sSfL`.
- Images: each is `cmp`-identical to its file in `verifier/evidence/`. Opened now: before-tooltip-light, after-tooltip-dark, after-edit-light; the five others carried from 3d33fd5: same bytes, opened then. Neutral sample text, no username or home path.
- Matches the diff (`git diff --stat 09acf15cf HEAD`, 30 files): tooltip, textarea, three new page modules (`diagramTooltip.ts`, `diagramTextField.ts`, `diagramLabelLook.ts`), toolbar, requirements, `docs/user/`, `CHANGELOG.md` line. No host or protocol file.
- Facts and boxes: behaviour claims in `verify.md` C1 to C8; `just check` in `work/gates/resolver-check-89543675f.txt` (`check: passed`); CI: `gh pr checks 943` no failure, heavy run 53237920329 `completed success` at this SHA; review: `log CR-771` move cf2dd54..8954367 "inspector approved at 89543675f"; requirements-update: `work/coder/r1.md`, `r3.md` and the `requirements/tiers/log.md` entry; changelog: the diff.
- Gaps and decisions: no `UNVERIFIED` claim. Known gaps match `work/coder/r1.md` (wrappingWidth), `r3.md` (toolbar), spec "Out of scope" (clip). Decisions match `r1.md` and `r2.md` (paste, tooltip below). No `issue:` line in the spec.
- `STALE` mark: none. Head unchanged since the proofs.

## Wording

Wording: Impacts: "Before (09acf15)" -> "Before (7f70039, same page and style code as 09acf15)"
Wording: Test plan: "Requirements: SwRS updated, markers in code and tests, `just requirements-update`" -> "Requirements: SwRS updated, markers in code and tests, `just requirements-update`, at 8954367"
Wording: Test plan: "Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`" -> "Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`, at 8954367"
