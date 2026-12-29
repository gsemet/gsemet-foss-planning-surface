# CR-741 Verifier (delta pass, rebase 903d814..e642933)

Result: VERIFIED. One half of C8 is unverified: no local `just check` ran at e642933; CI is green there.
Head: e642933050483540bbc573ee6f1d74752bb23589
open: C8, local `just check` half UNVERIFIED (see its heading)

Base b7b4044, PR 880. `gh pr view 880`: head e642933050483540bbc573ee6f1d74752bb23589, MERGEABLE CLEAN. `git status --porcelain` empty after every run below.
`git range-diff c83b861..903d814 b7b4044..e642933`: `903d814c = e6429330` (patch unchanged; e6429330 is e642933). Requirements changed on the base, so the figures are measured again.

## C1

C1: PASS (e642933). The six use cases go from "missing" to "covered", no other use case changes status.

| Figure | 0.22.0 (base b7b4044) | 0.23.1 (head e642933) |
| --- | --- | --- |
| Use cases covered | 102 of 108 | 108 of 108 |
| Requirements in the totals | 754 | 752 |
| SwRS implemented and tested | 640 of 642 | 640 of 640 |

- Head: `just requirements-report` (exit 0, installed `okf-schema 0.23.1`), reports in `work/scratch/delta-0.23.1/`.
- Base: `uvx --from "okf-schema[diagrams]==0.22.0" okfreq generate-report requirements` (exit 0), reports in `work/scratch/delta-0.22.0/`. Run on the head's tree: `git diff --numstat b7b4044..e642933` lists only CONTRIBUTING.md, pyproject.toml and uv.lock, so requirements, sources and tests are those of the base.
- `python -I verifier/compare.py <before> <after>` (`verifier/evidence/compare-delta-e642933.txt`):

```text
before: use cases=108 statuses={'covered': 102, 'missing': 6}
before: requirements total=754 fully_traceable=640/642
after: use cases=108 statuses={'covered': 108}
after: requirements total=752 fully_traceable=640/640
changed: StRS-MDOKFSTUDIO-DELIV-002 missing -> covered
changed: StRS-MDOKFSTUDIO-GFM-001 missing -> covered
changed: StRS-MDOKFSTUDIO-PREVIEW-001 missing -> covered
changed: StRS-MDOKFSTUDIO-TRUST-005 missing -> covered
changed: StRS-MDOKFSTUDIO-TRUST-006 missing -> covered
changed: StRS-MDOKFSTUDIO-WORK-001 missing -> covered
changed set is exactly the six, each missing -> covered: True
same use case ids in both: True
```

- Totals (`verifier/evidence/totals-delta-e642933.txt`): 0.22.0 `coverage_target_requirements 642, implemented 640, tested 640`; 0.23.1 `640, 640, 640`.
- Use cases missing with 0.22.0 and the SwRS holding each: GFM-001 by GFM-012, PREVIEW-001 by GFM-004, DELIV-002 by DELIV-049, TRUST-005 by TRUST-014, TRUST-006 by DELIV-030, WORK-001 by WORK-056. GFM-004 and GFM-012 are `status: deprecated`; the four others have `annotation_exemption: true` and `tested_in_files`.
- The figures equal those of the specification (measured on c83b861) and of the posted body.

## C2

C2: PASS (e642933). Same output:

```text
before: use cases linking GFM-004/GFM-012={'StRS-MDOKFSTUDIO-GFM-001': ['SwRS-MDOKFSTUDIO-GFM-012'], 'StRS-MDOKFSTUDIO-PREVIEW-001': ['SwRS-MDOKFSTUDIO-GFM-004']}
after: use cases linking GFM-004/GFM-012={}
after: generated_by={"tool": "okfreq", "version": "0.23.1", "command": "okfreq generate-report"}
```

## C3

C3: retired by the specification; nothing to judge.

## C4

C4: retired by the specification; nothing to judge.

## C5

C5: PASS (e642933). CI job `viewer-graph` (job 162235715798, run 52444603225, head_sha e642933, success). `gh run view --job 162235715798 --log`: `tests 60`, `pass 60`, `fail 0`, `cancelled 0`, `skipped 0`. Not rerun here.

## C6

C6: retired by the specification; nothing to judge.

## C7

C7: PASS (e642933). Run here because the CR changes the tool these checks run, and the base's requirements changed.

- `just requirements-lint`: exit 0, `use case diagrams: 108 StRS checked, all parse` (`verifier/requirements-lint-e642933.log`).
- `just requirements-ids-check`: exit 0, `check-requirement-ids: passed (0 ids added, 60 refs compared)`.
- `just requirements-update`: exit 0, `0 indexes updated`, `0 requirement OKF projections updated`; `git status --porcelain` empty afterwards.
- `okfreq validate requirements`: exit 0, 34 `W2`, 10 `W12` (`verifier/validate-e642933.log`), as in the specification.

## C8

C8: PASS for CI (e642933); UNVERIFIED for the local `just check` at e642933.

- CI: `gh pr view 880 --json statusCheckRollup` at e642933: static, static-unit, static-windows, static-windows-unit, security, visual-scope, viewer-graph, embed, visual 1 to 4, equality 1 to 4, report and checks are SUCCESS; release-check, toc-loop, integration, acceptance, stress, perf, gallery, tag-release, release and pages are SKIPPED. Run 52444603225.
- Local: `log CR-741` has no `just check` note at e642933; none was run here (the order: no `just check`, memory is low). The last one is "before first push at 903d814: just check: every step passed but unit (1 failure: flaky widthVerdictsInChromium test of the base commit b00798bb; file rerun passed 3/3)". It never exited 0.
- Why the verdict stands: the patch is identical (range-diff above), it changes no code and no test, and the project's completion gate accepts green CI at the same commit. That Chromium test is skipped in CI, so CI says nothing about it; it belongs to the base change.

## C9

C9: PASS (e642933).

- `git diff --numstat b7b4044..e642933`: `CONTRIBUTING.md 1 1`, `pyproject.toml 1 1`, `uv.lock 4 4`.
- The four `uv.lock` lines: the requested specifier `>=0.22.0` -> `>=0.23.1`, and the okf-schema entry's `version`, `sdist` and `wheels`. No other package moves. `uv lock --check`: exit 0.

## PR description

Not judged in this pass (order: the Driver updates `work/pr-body.md` and the posted body with the figures above afterwards). For that update: the three figure rows stay true on b7b4044; the Test plan's three boxes naming 903d814 are stale. CI and Viewer graph (60 passed, none skipped) are proven at e642933; `just check` is not, so its box can only keep 903d814 with the reason it is carried.
