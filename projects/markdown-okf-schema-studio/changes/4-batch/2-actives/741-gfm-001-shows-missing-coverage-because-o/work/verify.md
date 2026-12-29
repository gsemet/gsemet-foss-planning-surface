# CR-741 Verifier

Result: VERIFIED, with one noted exception on C8 (local `just check` red on a flaky test of the base commit, not the CR's). The posted PR description passes.
Head: 903d814cfe3ecb34927572f4546f02fe99b5489d
open: none
Exception: C8, see its heading.

All claims are judged at 903d814. PR 880, base b00798bb. `gh pr view 880` gives head 903d814cfe3ecb34927572f4546f02fe99b5489d, and the tree was clean at that head after every run below.

## C1

C1: PASS (903d814). The six use cases go from "missing" to "covered", no other use case changes status, the covered total goes from 102 to 108 of 108.

- After: `just requirements-report` (exit 0), JSON report copied to `work/scratch/verifier-0.23.1/`.
- Before: `uvx --from "okf-schema[diagrams]==0.22.0" okfreq generate-report requirements --output-json ...` (exit 0), in `work/scratch/verifier-0.22.0/`. Run on the head's tree: `git diff --numstat b00798bb..903d814c` shows only CONTRIBUTING.md, pyproject.toml and uv.lock, so requirements, sources and tests are those of the base.
- `python -I verifier/compare.py <before> <after>`, output in `verifier/evidence/compare-0.22.0-0.23.1.txt`:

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

## C2

C2: PASS (903d814). Same command output:

```text
before: use cases linking GFM-004/GFM-012={'StRS-MDOKFSTUDIO-GFM-001': ['SwRS-MDOKFSTUDIO-GFM-012'], 'StRS-MDOKFSTUDIO-PREVIEW-001': ['SwRS-MDOKFSTUDIO-GFM-004']}
after: use cases linking GFM-004/GFM-012={}
after: generated_by={"tool": "okfreq", "version": "0.23.1", "command": "okfreq generate-report"}
```

## C3

C3: retired by the specification (proved the purge, no longer done); nothing to judge.

## C4

C4: retired by the specification; nothing to judge.

## C5

C5: PASS (903d814). CI job `viewer-graph` (job 162222050736, run 52440489432, head_sha 903d814, success). Its recipe `ci-viewer-graph` runs `just requirements-chunks`, then `test:viewer-graph` with `STUDIO_REQUIRE_CHROMIUM=1` and `STUDIO_REQUIRE_REQUIREMENTS_REPORT=1`. `gh run view --job 162222050736 --log`: `tests 60`, `pass 60`, `fail 0`, `skipped 0`. Not rerun here.

## C6

C6: retired by the specification; nothing to judge.

## C7

C7: PASS (903d814). Run here because the CR changes the tool these checks run.

- `just requirements-lint`: exit 0 (`verifier/requirements-lint.log`; diagrams check: 108 StRS parse).
- `just requirements-ids-check`: exit 0, `check-requirement-ids: passed (0 ids added, 63 refs compared)`.
- `just requirements-update`: exit 0, `requirements-log: unchanged`, `0 files updated`, `0 requirement OKF projections updated`; `git status --porcelain` empty afterwards.
- Installed version: `okf-schema 0.23.1`. `okfreq validate`: exit 0, 34 `W2`, 10 `W12` (`verifier/validate.log`), the specification's figures.

## C8

C8: PASS for CI; EXCEPTION for the local `just check` (903d814). `just check` has not exited 0 at this head. It is accepted as not the CR's, on the grounds below.

- CI: every job that ran on PR 880 at 903d814 is SUCCESS (static, static-unit, static-windows, static-windows-unit, security, viewer-graph, embed, visual 1 to 4, equality 1 to 4, report, checks). The heavy jobs and the release jobs are SKIPPED (`gh pr view 880 --json statusCheckRollup`).
- Local: `work/before-push-check.log`: `check: FAILED (unit)`, `tests 9285, pass 9265, fail 1, skipped 3`; all other steps passed. The one failure is "Auto adds the probes of all tables before it reads one..." in `test/page/widthVerdictsInChromium.test.ts` (serialised elements counted more than once).
- Not the CR's: `git log -S` shows the test was added by the base commit b00798bb, which is not on origin/main; this CR changes no code and no test.
- Intermittent: Driver's note before first push: "file rerun passed 3/3"; Driver's message: failed in `just check` and in 1 of 2 isolated reruns. Not rerun here (order: no test run, memory is low).
- CI does not cover this test: in the `static-unit` artifact (`reports-static-unit-attempt-1`, `check/unit.log`) it is skipped, "no Chromium can start here". The CI green therefore says nothing about it; it belongs to the base change.

## C9

C9: PASS (903d814).

- `git diff --numstat b00798bb..903d814c`: `CONTRIBUTING.md 1 1`, `pyproject.toml 1 1`, `uv.lock 4 4`; the PR's file list is the same.
- The four `uv.lock` lines: the requested specifier `>=0.22.0` -> `>=0.23.1`, and the okf-schema entry's `version`, `sdist` and `wheels`. No dependency line and no other package moves. `uv lock --check`: exit 0.

## PR description

Checked as posted (`gh pr view 880 --json body`): PASS.

- Renders: headings, three tables and lists; no image, no fold.
- Matches the diff: the three files listed under Changes are the whole diff. Title equals the commit subject.
- Facts: the two tables equal C1. Reasons: in the 0.22.0 report GFM-001 and PREVIEW-001 are held back by the superseded GFM-012 and GFM-004; DELIV-002, TRUST-005, TRUST-006 and WORK-001 by DELIV-049, TRUST-014, DELIV-030 and WORK-056, each with `annotation_exemption: true` and `tested_in_files` in its file.
- Test plan: requirements boxes proven by C7; viewer graph box by C5; the unchecked Local gates box states C8's exception as the Driver's note records it; Review box: `log CR-741` has "r1 inspector approved at b00798bb" and "r1 approved, committed as 903d814"; CI box unchecked, to tick after this verdict.
- No `STALE` mark, no `issue:` line in the CR, no invented decision. No wording item.
