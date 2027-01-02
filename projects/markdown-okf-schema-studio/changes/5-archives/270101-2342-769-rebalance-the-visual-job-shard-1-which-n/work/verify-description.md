# CR-769 description check, PR 941

Result: VERIFIED
Head: b0dbc461af19ddcba6638cf146abbf89f86662af
open: none

## 1. Renders, and is the posted text (b0dbc46)

- `gh pr view 941 --json body,headRefOid,isDraft,title`: head b0dbc461a, draft; title `ci: spread the page tests over the visual jobs to stay within the limit`.
- `diff` of the posted body against `work/pr-body.md` (CR and trailing blank lines ignored): exit 0.
- Read as posted: the sections of `.github/PULL_REQUEST_TEMPLATE.md` in order, one well formed table, no fold, no image (no visual change), no empty section, no `STALE` mark.
- No CR, batch or round reference and no planning path. No `issue:` line in `intake/request.md`, so no ticket. No autonomous decision to list.

## 2. Matches the diff (b0dbc46)

- `git diff origin/main...HEAD` (base 9f30781c8, 8 files): `test:breakout-4` added with the three files and removed from `test:breakout`; `justfile` runs it in part 4 with `STUDIO_REQUIRE_CHROMIUM=1`; `test_workflows.py`, `visualScope.test.ts`, CONTRIBUTING.md, docs/how-we-test.md, SwRS-MDOKFSTUDIO-DELIV-035 and `requirements/tiers/log.md` follow. Nothing claimed is missing, nothing delivered is left out.
- No `.github/` file in the diff ("without raising any limit"); no `src/` file and no CHANGELOG.md ("no user-facing change", "no visual change").

## 3. Figures of the table and Known gaps (b0dbc46)

- After, pull request run: `gh run view 53214396805 --json headSha,event,conclusion,jobs` (b0dbc461a, pull_request, success): 471, 568, 388, 561 s.
- After, full run: same command on 53214542424 (b0dbc461a, workflow_dispatch, success): 535, 522, 427, 518 s. integration (1 to 3), every acceptance job, perf and stress (1, 2) are `success`; release-check, toc-loop, tag-release, pages and release are `skipped`.
- Before: `gh api repos/gsemet/markdown-okf-schema-studio/actions/runs/<run>/attempts/<n>/jobs` on the runs of `work/investigator/investigation.md`:

| Run (attempt) | visual | visual-2 | visual-3 | visual-4 |
| --- | --- | --- | --- | --- |
| 53187061928 (1) | 739, cancelled | 591 | 400 | 385 |
| 53193427661 (1) | 591 | 560 | 405 | 403 |
| 53193710000 (1) | 721, cancelled | 573 | 384 | 394 |
| 53193710000 (2, part 1 rerun) | 691 | 573 | 384 | 394 |
| 53200751152 (1) | 575 | 558 | 415 | 412 |

  Ranges "575 s to over 720 s", "558 to 591", "384 to 415", "385 to 412" match.
- Known gaps: the larger of each pair is 568 s (visual-2) and 561 s (visual-4).

## 4. Test plan boxes (b0dbc46)

- Tests fail on the previous code: tree of 9f30781c8 exported to scratch with the head's `test/build/test_workflows.py`, `pytest -k ci_visual`: 8 failed, 4 passed (`work/verifier/evidence/red-on-base.txt`; the export is removed). At the head, CI job static: `release-tests passed` (`verify.md` section 4).
- Requirements: DELIV-035 and the log are in the diff; `work/coder/r1.md` records `just requirements-update` (nothing else changed); `requirements-lint` passed in CI (`verify.md` section 4).
- Changelog: see section 2.
- Local gates: `work/gates/just-check-r1.log` ends `check: passed`; Driver's note `before first push at b0dbc46: just check: pass`.
- Review: `log CR-769`: `r1 inspector approved at 9f30781c8...`, then `r1 approved at 9f30781c8..., committed as b0dbc461af...`.
- CI green: `gh pr checks 941`: every job that ran is `pass`; full run 53214542424 `success`.
